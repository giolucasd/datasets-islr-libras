import abc
from pathlib import Path
from typing import Any

import pandas as pd

from islr_libras_datasets.libras_eqt_uece.config import LibrasEQTConfig
from islr_libras_datasets.libras_eqt_uece.metadata import MetadataManager


class LibrasEQTBase(abc.ABC):
    """Base dataset class for LIBRAS-EQT-UECE.

    Handles metadata scanning, vocabulary generation, fold/split filtering,
    and target extraction.
    """

    def __init__(self, config: LibrasEQTConfig):
        self.config = config
        self.manager = MetadataManager(self.config.root)

        # 1. Build full vocabulary across the subset to guarantee stable label mapping across train/val/test splits
        full_df = self.manager.get_metadata(subset=self.config.subset)
        self.labels: list[str] = sorted(full_df["gloss"].unique().tolist())
        self.label_to_index: dict[str, int] = {
            gloss: idx for idx, gloss in enumerate(self.labels)
        }
        self.index_to_label: dict[int, str] = {
            idx: gloss for gloss, idx in self.label_to_index.items()
        }

        # 2. Filter metadata based on split, fold, or explicit signers
        self.metadata: pd.DataFrame = self.manager.get_metadata(
            subset=self.config.subset,
            signers=self.config.signers,
            split=self.config.split,
            fold=self.config.fold,
        )

        self.instances: list[str] = self.metadata["instance_id"].tolist()

        # 3. Build target mapping
        self.targets: dict[str, int | str] = {}
        self._load_targets()

    def _load_targets(self) -> None:
        """Maps each instance ID to either its label index or gloss string."""
        for _, row in self.metadata.iterrows():
            instance_id = row["instance_id"]
            gloss = row["gloss"]
            if self.config.target == "sign_index":
                self.targets[instance_id] = self.label_to_index[gloss]
            else:
                self.targets[instance_id] = gloss

    def __len__(self) -> int:
        return len(self.instances)

    @abc.abstractmethod
    def __getitem__(self, index: int) -> Any:
        pass


class LibrasEQTDataset(LibrasEQTBase):
    """Default PyTorch dataset implementation for LIBRAS-EQT-UECE.

    Returns instance metadata, target, and absolute video path.
    """

    def __getitem__(self, index: int) -> dict[str, Any]:
        row = self.metadata.iloc[index]
        instance_id = row["instance_id"]
        target = self.targets[instance_id]
        video_path = Path(self.config.root) / row["file_path"]

        return {
            "instance_id": instance_id,
            "video_path": str(video_path),
            "target": target,
            "gloss": row["gloss"],
            "item_id": row["item_id"],
            "item_type": row["item_type"],
            "signer": row["signer"],
        }
