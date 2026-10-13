import re
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from islr_libras_datasets.libras_eqt_uece.item_mapping import ISOLATED_ITEM_IDS


class MetadataManager:
    """Scans LIBRAS-EQT-UECE directories and filters instances in memory."""

    def __init__(self, root: str):
        self.root = Path(root)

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

            match = re.match(r"^(\d+)_(.+)$", item_dir.name.strip())
            if not match:
                continue

            item_id = int(match.group(1))
            gloss = match.group(2).strip()
            item_type = "isolated" if item_id in ISOLATED_ITEM_IDS else "continuous"

            for informant_dir in item_dir.iterdir():
                if not informant_dir.is_dir() or informant_dir.name.startswith("."):
                    continue

                signer = informant_dir.name.strip()  # e.g., "INFORMANTE 1"

                for file_path in informant_dir.iterdir():
                    if file_path.suffix.lower() == ".mp4":
                        instance_id = f"{item_id}_{signer}_{file_path.stem}"
                        records.append(
                            {
                                "instance_id": instance_id,
                                "item_id": item_id,
                                "gloss": gloss,
                                "item_type": item_type,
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
        subset: str = "all",
        signers: Sequence[str] | None = None,
        split: str = "all",
        fold: int | None = None,
    ) -> pd.DataFrame:
        """Generates and filters metadata based on config settings."""
        df = self.scan_directory()
        if df.empty:
            return df

        # 1. Filter by subset ('isolated' or 'continuous')
        if subset in ["isolated", "continuous"]:
            df = df[df["item_type"] == subset]

        # 2. Manual Signer Selection (Overrides CV split if provided)
        if signers is not None and len(signers) > 0:
            norm_signers = [
                s if s.upper().startswith("INFORMANTE") else f"INFORMANTE {s}"
                for s in signers
            ]
            df = df[df["signer"].isin(norm_signers)]

        # 3. 5-Fold Stratified Cross Validation Scheme (3 Train : 1 Val : 1 Test)
        elif fold is not None or split in ["train", "val", "test"]:
            active_fold = fold if fold is not None else 0
            if not (0 <= active_fold <= 4):
                raise ValueError(
                    f"Fold index must be between 0 and 4, got {active_fold}"
                )

            all_signers = [f"INFORMANTE {i}" for i in range(1, 6)]

            # Deterministic rotation of signers across folds
            test_signer = all_signers[(active_fold + 4) % 5]
            val_signer = all_signers[(active_fold + 3) % 5]
            train_signers = [
                s for s in all_signers if s not in (test_signer, val_signer)
            ]

            if split == "train":
                df = df[df["signer"].isin(train_signers)]
            elif split == "val":
                df = df[df["signer"] == val_signer]
            elif split == "test":
                df = df[df["signer"] == test_signer]

        return df.reset_index(drop=True)
