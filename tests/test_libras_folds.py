import os
from collections import Counter
from pathlib import Path

import pytest

# Adjust the import path to where these live in the lib.
from datasets_islr_libras.libras_eqt_uece import (
    LibrasEQTConfig,
    LibrasEQTDataset,
)
from datasets_islr_libras.libras_eqt_uece.metadata import SIGNERS, rotation

ROOT = os.environ["LIBRAS_EQT_ROOT"]
NUM_FOLDS, REPS = 5, 6
SIGNERS_PER_SPLIT = {"train": 3, "val": 1, "test": 1}

EXPECTED_SIZES = {
    0: (864, 288, 287),
    1: (864, 287, 288),
    2: (863, 288, 288),
    3: (863, 288, 288),
    4: (863, 288, 288),
}


def test_rotation_scheme():
    test_signers = []
    for fold in range(NUM_FOLDS):
        train, val, test = rotation(fold)
        assert len(train) == 3
        assert len({*train, val, test}) == len(SIGNERS)  # disjoint, full cover
        test_signers.append(test)
    assert sorted(test_signers) == sorted(SIGNERS)  # each signer tested once


def test_rotation_rejects_invalid_fold():
    for bad in (-1, NUM_FOLDS):
        with pytest.raises(ValueError):
            rotation(bad)


@pytest.mark.skipif(ROOT is None, reason="Set LIBRAS_EQT_ROOT to run data checks.")
def test_exclusions():
    on = LibrasEQTDataset(LibrasEQTConfig(root=ROOT, split="all"))
    off = LibrasEQTDataset(
        LibrasEQTConfig(root=ROOT, split="all", apply_exclusions=False)
    )
    removed = set(off.instances) - set(on.instances)
    assert removed == {f"152_INFORMANTE 4_IMG_{n}" for n in range(7013, 7019)}
    assert set(on.instances) <= set(off.instances)


@pytest.mark.skipif(ROOT is None, reason="Set LIBRAS_EQT_ROOT to run data checks.")
@pytest.mark.parametrize("fold", range(NUM_FOLDS))
def test_fold_contents(fold):
    def load(split: str, fold_: int | None = None):
        return LibrasEQTDataset(LibrasEQTConfig(root=ROOT, split=split, fold=fold_))

    datasets = {s: load(s, fold) for s in SIGNERS_PER_SPLIT}
    all_ds = load("all")

    paths = {
        s: [ds[i]["video_path"] for i in range(len(ds))] for s, ds in datasets.items()
    }
    all_paths = {all_ds[i]["video_path"] for i in range(len(all_ds))}

    flat = [p for ps in paths.values() for p in ps]
    assert len(flat) == len(set(flat)), "splits overlap or contain duplicates"
    assert set(flat) == all_paths, "splits do not cover the full dataset"

    n_classes = len(all_ds.labels)
    for split, ds in datasets.items():
        counts = Counter(ds[i]["target"] for i in range(len(ds)))
        assert len(counts) == n_classes, f"{split}: missing classes"

    sizes = tuple(len(datasets[s]) for s in ("train", "val", "test"))
    assert sizes == EXPECTED_SIZES[fold], f"fold {fold}: sizes changed: {sizes}"
