import re
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from datasets_islr_libras.libras_eqt_uece.exclusions import EXCLUDED_RECORDINGS
from datasets_islr_libras.libras_eqt_uece.item_mapping import ISOLATED_ITEM_IDS

SIGNERS = tuple(f"INFORMANTE {i}" for i in range(1, 6))


def rotation(fold: int) -> tuple[list[str], str, str]:
    """Returns (train_signers, val_signer, test_signer) for a CV fold.

    Rotating 3 train : 1 val : 1 test over the 5 per-item signer labels.
    The test label of fold k is the one at index (k + 4) % 5, and the
    validation label is the one preceding it. Labels are local to each item,
    so this is a signer-label-held-out scheme, not signer-independent across
    items.
    """
    n = len(SIGNERS)
    if not 0 <= fold < n:
        raise ValueError(f"Fold index must be between 0 and {n - 1}, got {fold}")
    test = SIGNERS[(fold + n - 1) % n]
    val = SIGNERS[(fold + n - 2) % n]
    train = [s for s in SIGNERS if s not in (test, val)]
    return train, val, test


class MetadataManager:
    """Scans LIBRAS-EQT-UECE directories and filters instances in memory."""

    def __init__(self, root: str, apply_exclusions: bool = True):
        self.root = Path(root)
        self.apply_exclusions = apply_exclusions

    def scan_directory(self) -> pd.DataFrame:
        """Scans folder structure: `{item_id}_{gloss}/{informant}/{video_file}`."""
        records = []
        if not self.root.exists():
            raise FileNotFoundError(
                f"Dataset root directory does not exist: {self.root}"
            )

        for item_dir in self.root.iterdir():
            if not item_dir.is_dir() or item_dir.name.startswith("."):
                continue

            match = re.match(r"^(\d+)_([\s\S]+)$", item_dir.name.strip())
            if not match:
                continue

            item_id = int(match.group(1))
            gloss = match.group(2).strip()

            if item_id not in ISOLATED_ITEM_IDS:
                continue

            for informant_dir in item_dir.iterdir():
                if not informant_dir.is_dir() or informant_dir.name.startswith("."):
                    continue

                signer = informant_dir.name.strip()  # e.g., "INFORMANTE 1"
                excluded = (
                    EXCLUDED_RECORDINGS.get((item_id, signer), frozenset())
                    if self.apply_exclusions
                    else frozenset()
                )

                for file_path in informant_dir.iterdir():
                    if file_path.suffix.lower() != ".mp4" or file_path.stem in excluded:
                        continue
                    instance_id = f"{item_id}_{signer}_{file_path.stem}"
                    records.append(
                        {
                            "instance_id": instance_id,
                            "item_id": item_id,
                            "gloss": gloss,
                            "signer": signer,
                            "file_path": str(file_path.relative_to(self.root)),
                        }
                    )

        df = pd.DataFrame(records)
        if not df.empty:
            df = df.sort_values(by=["item_id", "signer", "instance_id"]).reset_index(
                drop=True
            )
        return df

    def get_metadata(
        self,
        signers: Sequence[str] | None = None,
        split: str = "all",
        fold: int | None = None,
    ) -> pd.DataFrame:
        """Generates and filters metadata based on config settings."""
        df = self.scan_directory()
        if df.empty:
            return df

        # 1. Manual Signer Selection (Overrides CV split if provided)
        if signers is not None and len(signers) > 0:
            norm_signers = [
                s if s.upper().startswith("INFORMANTE") else f"INFORMANTE {s}"
                for s in signers
            ]
            return df[df["signer"].isin(norm_signers)].reset_index(drop=True)

        # 2. Extract fold index if specified via split="fold_X"
        active_fold = fold
        if active_fold is None and split.startswith("fold_"):
            try:
                active_fold = int(split.split("_")[1])
            except ValueError:
                raise ValueError(
                    f"Invalid split string '{split}'. Expected 'fold_0' through 'fold_4'."
                )

        # 3. Rotating 3 train : 1 val : 1 test scheme over the per-item signer
        #    labels (see `rotation`). Not stratified.
        if active_fold is not None or split in ["train", "val", "test"]:
            train_signers, val_signer, test_signer = rotation(
                active_fold if active_fold is not None else 0
            )
            if split == "train":
                df = df[df["signer"].isin(train_signers)]
            elif split == "val":
                df = df[df["signer"] == val_signer]
            elif split == "test":
                df = df[df["signer"] == test_signer]

        return df.reset_index(drop=True)
