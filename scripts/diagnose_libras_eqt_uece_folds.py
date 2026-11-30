"""Prints per-label deviations and per-fold sizes for LIBRAS-EQT-UECE."""

import os
from collections import Counter

from datasets_islr_libras.libras_eqt_uece import (
    LibrasEQTConfig,
    LibrasEQTDataset,
)
from datasets_islr_libras.libras_eqt_uece.metadata import rotation

ROOT = os.environ["LIBRAS_EQT_ROOT"]
NUM_FOLDS, REPS = 5, 6


def load(split: str, fold: int) -> LibrasEQTDataset:
    return LibrasEQTDataset(LibrasEQTConfig(root=ROOT, split=split, fold=fold))


sizes = {}
print("== Deviations per signer label (val split of each fold) ==")
for fold in range(NUM_FOLDS):
    _, val_signer, _ = rotation(fold)  # val labels cover each label exactly once
    ds = load("val", fold)
    counts = Counter(ds[i]["target"] for i in range(len(ds)))
    print(f"{val_signer}: n={len(ds)}")
    for cls, name in ds.index_to_label.items():
        n = counts.get(cls, 0)
        if n != REPS:
            print(f"    {name}: {n}")
            if n > REPS:  # list the files of over-represented classes
                for i in range(len(ds)):
                    if ds[i]["target"] == cls:
                        print(f"        {ds[i]['video_path']}")
    sizes[fold] = tuple(len(load(s, fold)) for s in ("train", "val", "test"))

print("\n== Paste into tests/test_libras_folds.py ==")
print("EXPECTED_SIZES = {")
for fold, s in sizes.items():
    print(f"    {fold}: {s},")
print("}")
