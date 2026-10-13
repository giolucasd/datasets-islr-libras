from collections.abc import Sequence
from dataclasses import dataclass


@dataclass
class LibrasEQTConfig:
    """Configuration class for the LIBRAS-EQT-UECE dataset.

    Args:
        root: Path to the root directory of the LIBRAS-EQT-UECE dataset.
        subset: Select dataset subset - 'all', 'isolated' (55 signs), or 'continuous' (123 sentences).
        split: Select split - 'all', 'train', 'val', 'test', or 'fold_X' (where X is 0-4).
        fold: Optional integer (0 to 4) specifying the fold for 5-fold CV.
        signers: Optional sequence of signers to include (e.g., ("INFORMANTE 1", "INFORMANTE 2")
                 or ("1", "2")). Overrides fold/split signer selection if provided.
        target: Specify target format returned with features ('sign_index' or 'sign_gloss').
        sequence_max_length: Optional maximum frame sequence length for padding/truncation.
    """

    root: str
    subset: str = "all"
    split: str = "all"
    fold: int | None = None
    signers: Sequence[str] | None = None

    target: str = "sign_index"

    sequence_max_length: int | None = None
