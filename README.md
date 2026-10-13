# islr-libras-datasets

A lightweight Python library for indexing, filtering, and loading Brazilian Sign Language (LIBRAS) datasets for Isolated Sign Language Recognition (ISLR).

## Features

- **Framework Agnostic**: Pure Python + Pandas pipeline (compatible with PyTorch, TensorFlow, JAX, or OpenCV pipelines).
- **LIBRAS-EQT-UECE Support**: Out-of-the-box metadata extraction and dataset handling for the LIBRAS-EQT-UECE dataset.
- **5-Fold Cross-Validation**: Built-in stratified train/validation/test splits (3:1:1 ratio) matching the baseline benchmark scheme.
- **Custom Signer Partitioning**: Manual control to select custom signers/informants for specific evaluation setups.

---

## Installation

Install via `pip` or `uv`:

```bash
pip install islr-libras-datasets

```

Or using `uv`:

```bash
uv add islr-libras-datasets

```

---

## Supported Datasets

### LIBRAS-EQT-UECE

The **LIBRAS-EQT-UECE** dataset contains 178 sequence items (55 isolated signs and 123 continuous sentences) recorded across 6 signers with 6 repetitions each (5340 videos total).

#### Downloading the Dataset

Download the raw dataset directly from Zenodo:

* **Zenodo DOI**: [10.5281/zenodo.21398895](https://zenodo.org/records/21398895)

Ensure the extracted directory layout looks like:

```text
LIBRAS-EQT-UECE/
├── 100_Cair./
│   ├── INFORMANTE 1/
│   │   ├── video_1.mp4
│   │   └── ...
│   └── INFORMANTE 2/
├── 103_Não sei./
└── ...

```

---

## Quick Start

### Basic Dataset Loading

```python
from islr_libras_datasets.libras_eqt_uece import LibrasEQTConfig, LibrasEQTDataset

# 1. Initialize configuration
config = LibrasEQTConfig(
    root="/path/to/LIBRAS-EQT-UECE",
    subset="all",       # Options: 'all', 'isolated', 'continuous'
    split="all",        # Options: 'all', 'train', 'val', 'test'
    target="sign_index" # Options: 'sign_index', 'sign_gloss'
)

# 2. Instantiate dataset
dataset = LibrasEQTDataset(config)

print(f"Total instances: {len(dataset)}")
print(f"Total classes: {len(dataset.labels)}")

# 3. Access an instance
sample = dataset[0]
print(sample)
# Output:
# {
#     'instance_id': '100_INFORMANTE 1_IMG_4550',
#     'video_path': '/path/to/LIBRAS-EQT-UECE/100_Cair./INFORMANTE 1/IMG_4550.mp4',
#     'target': 0,
#     'gloss': 'Cair.',
#     'item_id': 100,
#     'item_type': 'isolated',
#     'signer': 'INFORMANTE 1'
# }

```

---

### 5-Fold Cross-Validation

The dataset provides 5-fold signer-stratified splits (3 train signers : 1 validation signer : 1 test signer per sign):

```python
dataset_root = "/path/to/LIBRAS-EQT-UECE"

# Loop across all 5 folds
for fold in range(5):
    train_cfg = LibrasEQTConfig(root=dataset_root, split="train", fold=fold)
    val_cfg   = LibrasEQTConfig(root=dataset_root, split="val", fold=fold)
    test_cfg  = LibrasEQTConfig(root=dataset_root, split="test", fold=fold)

    train_ds = LibrasEQTDataset(train_cfg)
    val_ds   = LibrasEQTDataset(val_cfg)
    test_ds  = LibrasEQTDataset(test_cfg)

    print(f"Fold {fold} -> Train: {len(train_ds)} | Val: {len(val_ds)} | Test: {len(test_ds)}")

```

---

### Custom Signer Selection

You can manually pick specific informants, overriding fold settings:

```python
config = LibrasEQTConfig(
    root="/path/to/LIBRAS-EQT-UECE",
    signers=("1", "2", "3") # Selects 'INFORMANTE 1', 'INFORMANTE 2', 'INFORMANTE 3'
)

dataset = LibrasEQTDataset(config)

```

---

## Configuration Reference (`LibrasEQTConfig`)

| Argument | Type | Default | Description |
| --- | --- | --- | --- |
| `root` | `str` | *Required* | Path to dataset root directory. |
| `subset` | `str` | `"all"` | Subset filter: `"all"`, `"isolated"`, or `"continuous"`. |
| `split` | `str` | `"all"` | Partition selection: `"all"`, `"train"`, `"val"`, or `"test"`. |
| `fold` | `Optional[int]` | `None` | Active fold index (`0` to `4`) for 5-fold cross-validation. |
| `signers` | `Optional[Sequence[str]]` | `None` | Explicit list of signers to include (e.g. `("1", "2")`). |
| `target` | `str` | `"sign_index"` | Target type returned: `"sign_index"` (integer) or `"sign_gloss"` (string). |
| `sequence_max_length` | `Optional[int]` | `None` | Optional limit for sequence length handling in downstream code. |

---

## Citation

If you use LIBRAS-EQT-UECE in your research, please cite the dataset paper:

```bibtex
@article{moraes2026libras,
  title={LIBRAS-EQT-UECE: A Dataset for Isolated and Continuous Brazilian Sign Language Recognition and Translation},
  author={Moraes, Jo{\~a}o MM and Moreira, Edson RP and Uchoa, Italo VO and Nascimento, Ant{\^o}nio DC and Ferreira, Ian BD and Dias, Camila P and Chagas, Matheus L and Santos, Ilana F and Cavalcante, Mariana M and Maia, Paulo H and others},
  journal={IEEE Access},
  volume={14},
  pages={112755--112773},
  year={2026},
  publisher={IEEE}
}

```