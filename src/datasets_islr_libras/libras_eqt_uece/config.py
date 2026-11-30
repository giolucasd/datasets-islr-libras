from collections.abc import Sequence
from dataclasses import dataclass


@dataclass
class LibrasEQTConfig:
    """Configuration class for the LIBRAS-EQT-UECE isolated dataset.

    Args:
        root: Path to the root directory of the LIBRAS-EQT-UECE dataset.
        split: Select split - 'all', 'train', 'val', 'test', or 'fold_X' (where X is 0-4).
        fold: Optional integer (0 to 4) selecting the rotation of per-item signer
              labels (3 train : 1 val : 1 test); see `rotation`. Defaults to 0 when
              split is 'train', 'val' or 'test' and fold is None.
        signers: Optional sequence of signers to include (e.g., ("INFORMANTE 1", "INFORMANTE 2")
                 or ("1", "2")). Overrides fold/split signer selection if provided.
        target: Target format returned ('sign_index' or 'sign_gloss').
        sequence_max_length: Optional maximum frame sequence length for padding/truncation.
        apply_exclusions: If True (default), drops the recordings listed in
            `EXCLUDED_RECORDINGS` (see exclusions.py). Set to False to access the
            raw selected data.
    """

    root: str
    split: str = "all"
    fold: int | None = None
    signers: Sequence[str] | None = None

    target: str = "sign_index"

    sequence_max_length: int | None = None

    apply_exclusions: bool = True
