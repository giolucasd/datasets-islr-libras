"""Item category mapping for LIBRAS-EQT-UECE.

Defines the 55 isolated signs (single LIBRAS signs or short lexical items).
All other item IDs in the dataset default to continuous sentences.
"""

ISOLATED_ITEM_IDS: set[int] = {
    2,  # Sim.
    7,  # Quero.
    23,  # e-mail
    24,  # whatsapp
    91,  # Faltar.
    92,  # Energia.
    93,  # Solicitar.
    94,  # Serviço.
    95,  # Informar.
    96,  # Mesmo.
    97,  # Rua.
    98,  # Toda.
    99,  # Oscilar.
    100,  # Cair.
    101,  # Alguns.
    102,  # Cômodo.
    104,  # Motivo.
    105,  # Árvore.
    106,  # Poste.
    107,  # Raio.
    108,  # Intervenção.
    109,  # Terceiros.
    110,  # Menos.
    111,  # Mais.
    112,  # Instável.
    113,  # Religar.
    114,  # Oscilar.
    115,  # Luz.
    146,  # JÁ
    147,  # AINDA
    148,  # HAVER
    149,  # PAGO
    150,  # PRÓXIMA
    151,  # ANTERIOR
    152,  # AVANÇAR
    153,  # PÁGINA
    154,  # COMUM
    155,  # URGÊNCIA
    180,  # Cadastrar.
    181,  # Digital.
    204,  # Data.
    205,  # Vencimento.
    206,  # Dez.
    207,  # Quinze.
    208,  # Trinta.
    103,  # Não sei.
    139,  # SOMENTE ALGUNS CÔMODOS
    140,  # Casa toda.
    178,  # Religação comum.
    179,  # Religar com urgência.
    202,  # Não quero.
    224,  # Dia 01.
    225,  # Dia 10.
    226,  # Dia 15.
    227,  # Dia 30.
}
