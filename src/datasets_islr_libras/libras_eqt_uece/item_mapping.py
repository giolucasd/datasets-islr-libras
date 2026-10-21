"""Item category mapping for LIBRAS-EQT-UECE.

Defines the isolated signs (single LIBRAS signs or short lexical items).
All other item IDs in the dataset default to continuous sentences.
"""

ISOLATED_ITEM_IDS: set[int] = {
    2,  # 2_Sim.
    7,  # 7_Quero.
    23,  # 23_e-mail
    24,  # 24_whatsapp
    91,  # 91_Faltar.
    92,  # 92_Energia.
    93,  # 93_Solicitar.
    94,  # 94_Serviço.
    95,  # 95_Informar.
    96,  # 96_Mesmo.
    97,  # 97_Rua.
    98,  # 98_Toda.
    99,  # 99_Oscilar.
    100,  # 100_Cair.
    101,  # 101_Alguns.
    102,  # 102_Cômodo.
    103,  # 103_Não sei.
    104,  # 104_Motivo.
    105,  # 105_Árvore.
    106,  # 106_Poste.
    107,  # 107_Raio.
    108,  # 108_Intervenção.
    109,  # 109_Terceiros.
    110,  # 110_Menos.
    111,  # 111_Mais.
    112,  # 112_Instável.
    113,  # 113_Religar.
    115,  # 115_Luz.
    132,  # 132_Luz oscilando.
    140,  # 140_Casa toda.
    146,  # 146_JÁ
    147,  # 147_AINDA
    148,  # 148_HAVER
    149,  # 149_PAGO
    150,  # 150_PRÓXIMA
    151,  # 151_ANTERIOR
    152,  # 152_AVANÇAR
    153,  # 153_PÁGINA
    154,  # 154_COMUM
    155,  # 155_URGÊNCIA
    165,  # 165_Página anterior.
    167,  # 167_Ir para o fim.
    180,  # 180_Cadastrar.
    181,  # 181_Digital.
    202,  # 202_Não quero.
    204,  # 204_Data.
    205,  # 205_Vencimento.
    233,  # 233_Está errado.
}

# NOTE: Those are the 48 signs defined as isolated signs by Giovanne Mariano and do not match the 55 signs described in the original paper.
# The following signs are not part of the selected dataset, being kept out of the selected dataset:
#   Sign "114_Oscilar." is phonoligcally similar to "132_Luz oscilando." and have a less semantically aligned gloss, being kept out of the selected dataset.
#   Sign "144_Caiu um raio." is phonoligcally similar to "107_Raio." and have a less semantically aligned gloss, being kept out of the selected dataset.
#   Signs "206_Dez.",
#       "207_Quinze.",
#       "208_Trinta.",
#       "224_Dia 01.",
#       "225_Dia 10.",
#       "226_Dia 15." and
#       "224_Dia 30."
#       are not part of the selected dataset because they are not Libras vocabulary items, being kept out of the selected dataset.
# The following signs are not described with one single gloss, but are included because they are realized in a single isolated sign:
#   Sign "103_Não sei."
#   Sign "132_Luz oscilando."
#   Sign "140_Casa toda."
#   Sign "165_Página anterior."
#   Sign "167_Ir para o fim."
#   Sign "202_Não quero."
#   Sign "233_Está errado."
