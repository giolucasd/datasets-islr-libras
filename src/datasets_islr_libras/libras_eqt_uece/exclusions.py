"""Recordings excluded from the selected LIBRAS-EQT-UECE dataset."""

# (item_id, signer label) -> file stems excluded from the dataset.
#
# 152_AVANÇAR, INFORMANTE 4: this signer recorded two variants of the sign.
# IMG_7007-IMG_7012 are kept; IMG_7013-IMG_7018 are a second variant that no
# other signer performs, so it cannot be learned from (or evaluated across)
# signers. Verified manually.
EXCLUDED_RECORDINGS: dict[tuple[int, str], frozenset[str]] = {
    (152, "INFORMANTE 4"): frozenset(f"IMG_{n}" for n in range(7013, 7019)),
}
