import random
from .nome import gerar_nome_completo, gerar_primeiro_nome, gerar_sobrenome

# ==================== COMPONENTES ====================

SUFIXOS_NATURAIS = [
    'ofc', 'real', 'original', 'raiz', 'braba', 'top',
    'cria', 'fi', 'boy', 'gata',
    'vibes', 'life', 'daily', 'style', 'mood', 'era',
]

SUFIXOS_CIDADES = [
    'rj', 'sp', 'bh', 'rio', 'salvador', 'recife',
    'fortaleza', 'curitiba', 'floripa', 'poa', 'natal',
    'brasilia', 'manaus', 'br', 'brasil',
]

PREFIXOS = [
    'the', 'ofc', 'so', 'e', 'a', 'o', 'real', 'meu',
]


def _gerar_numeros():
    return random.choice([
        '11', '21', '31', '41', '51', '61', '71', '81', '85', '92',
        '99', '00', '01', '02', '03', '04', '05', '06', '07', '08', '09',
        '10', '12', '13', '14', '15', '16', '17', '18', '19', '20',
        '22', '23', '24', '25', '26', '27', '28', '29', '30',
        '69', '77', '88', '99', '00', '13', '21',
    ])


def gerar_username_brasileiro(usar_numero=True, usar_prefixo=False):
    primeiro = gerar_primeiro_nome().lower()
    sobrenome = gerar_sobrenome().lower()

    sep = random.choice(['.', '_'])

    padroes = [
        f"{primeiro}{sep}{sobrenome}",
        f"{primeiro}{sep}{sobrenome[0]}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_CIDADES)}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_NATURAIS)}",
        f"{random.choice(PREFIXOS)}{sep}{primeiro}",
        f"{primeiro}{sep}{sobrenome}{sep}{random.choice(['ofc', 'real', 'br'])}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_NATURAIS)}{sep}{sobrenome[0]}",
        f"{primeiro[0]}{sep}{sobrenome}",
        f"{primeiro}{sobrenome[0]}{sep}{random.choice(SUFIXOS_CIDADES)}",
        f"{primeiro}{sep}{sobrenome[0]}{sep}{random.choice(SUFIXOS_NATURAIS)}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_CIDADES)}{sep}{sobrenome[0]}",
        f"e{sep}{primeiro}",
        f"so{sep}{primeiro}",
        f"{primeiro}{sep}real",
        f"{primeiro}{sep}{sobrenome}{sep}{_gerar_numeros()[0]}",
    ]

    username = random.choice(padroes)
    numeros = _gerar_numeros()
    return f"{username}{numeros}"


def gerar_username_personalizado(nome, sobrenome=None, formato=0, numero=True):
    nome = nome.lower().strip()
    if sobrenome:
        sobrenome = sobrenome.lower().strip()
    else:
        sobrenome = gerar_sobrenome().lower()

    sep = random.choice(['.', '_'])

    formatos = [
        f"{nome}{sep}{sobrenome}",
        f"{nome}{sep}{sobrenome[0]}",
        f"{nome}{sep}{random.choice(SUFIXOS_CIDADES)}",
        f"{nome}{sep}{random.choice(SUFIXOS_NATURAIS)}",
        f"{random.choice(PREFIXOS)}{sep}{nome}",
        f"{nome}{sep}{sobrenome}{sep}{random.choice(['ofc', 'real', 'br'])}",
        f"{nome}{sep}{random.choice(SUFIXOS_NATURAIS)}{sep}{sobrenome[0]}",
        f"so{sep}{nome}",
        f"{nome}{sep}real",
        f"{nome}{sep}{sobrenome[0]}{sep}{random.choice(SUFIXOS_NATURAIS)}",
    ]

    username = formatos[formato % len(formatos)]

    if numero:
        username = f"{username}{_gerar_numeros()}"

    return username


def gerar_username_aleatorio():
    primeiro = gerar_primeiro_nome().lower()
    sobrenome = gerar_sobrenome().lower()
    sep = random.choice(['.', '_'])

    formatos = [
        f"{primeiro}{sep}{sobrenome}",
        f"{primeiro}{sep}{sobrenome[0]}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_CIDADES)}",
        f"{primeiro}{sep}{random.choice(SUFIXOS_NATURAIS)}",
        f"{random.choice(PREFIXOS)}{sep}{primeiro}",
        f"{primeiro}{sep}{sobrenome}{sep}{random.choice(['ofc', 'real', 'br'])}",
        f"so{sep}{primeiro}",
        f"{primeiro}{sep}real",
    ]

    return f"{random.choice(formatos)}{_gerar_numeros()}"


def gerar_lista_usernames(quantidade=10):
    vistos = set()
    resultados = []
    tentativas = 0
    while len(resultados) < quantidade and tentativas < quantidade * 5:
        u = gerar_username_brasileiro()
        if u not in vistos:
            vistos.add(u)
            resultados.append(u)
        tentativas += 1
    return resultados
