import re
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

from datasets_islr_libras.libras_eqt_uece.item_mapping import ISOLATED_ITEM_IDS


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

                for file_path in informant_dir.iterdir():
                    if file_path.suffix.lower() == ".mp4":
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

        # 3. 5-Fold Stratified Cross Validation Scheme (3 Train : 1 Val : 1 Test)
        if active_fold is not None or split in ["train", "val", "test"]:
            current_fold = active_fold if active_fold is not None else 0
            if not (0 <= current_fold <= 4):
                raise ValueError(
                    f"Fold index must be between 0 and 4, got {current_fold}"
                )

            all_signers = [f"INFORMANTE {i}" for i in range(1, 6)]

            # Deterministic rotation of signers across folds
            test_signer = all_signers[(current_fold + 4) % 5]
            val_signer = all_signers[(current_fold + 3) % 5]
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
