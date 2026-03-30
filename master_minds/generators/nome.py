import random

PRIMEIROS_NOMES_M = [
    "Lucas", "Gabriel", "Matheus", "João", "Pedro", "Rafael", "Carlos", "Bruno",
    "Diego", "Fernando", "Leonardo", "Gustavo", "Marcos", "Felipe", "André",
    "Rodrigo", "Henrique", "Vitor", "Thiago", "Daniel", "Caio", "Fabio",
    "Renato", "Ricardo", "Alex", "Samuel", "Paulo", "Julio", "Eduardo",
    "Marcelo", "Vinicius", "Igor", "Guilherme", "Hugo", "Leonardo", "Arthur"
]

PRIMEIROS_NOMES_F = [
    "Ana", "Maria", "Julia", "Camila", "Gabriela", "Patricia", "Amanda", "Bruna",
    "Juliana", "Carolina", "Bianca", "Larissa", "Beatriz", "Sofia", "Isabella",
    "Luana", "Nicole", "Fernanda", "Carolina", "Mariana", "Rafaela", "Isadora",
    "Leticia", "Monica", "Sabrina", "Priscila", "Daniela", "Claudia", "Vanessa",
    "Carla", "Talita", "Adriana", "Renata", "Aline", "Paula", "Victoria"
]

SOBRENOMES = [
    "Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves",
    "Pereira", "Lima", "Gomes", "Costa", "Ribeiro", "Martins", "Carvalho",
    "Rocha", "Almeida", "Nascimento", "Araujo", "Melo", "Barbosa", "Cardoso",
    "Correia", "Dias", "Fernandes", "Freitas", "Machado", "Moreira", "Nunes",
    "Pinto", "Ramos", "Sales", "Teixeira", "Veloso", "Vieira", "Andrade",
    "Bastos", "Castro", "Dantas", "Esteves", "Farias", "Goncalves", "Leite",
    "Moraes", "Noronha", "Pires", "Quaresma", "Reis", "Sampaio", "Tavares"
]

def gerar_nome_completo(genero=None):
    if genero is None:
        genero = random.choice(['M', 'F'])
    
    if genero == 'M':
        primeiro = random.choice(PRIMEIROS_NOMES_M)
    else:
        primeiro = random.choice(PRIMEIROS_NOMES_F)
    
    sobrenome1 = random.choice(SOBRENOMES)
    sobrenome2 = random.choice(SOBRENOMES)
    
    while sobrenome2 == sobrenome1:
        sobrenome2 = random.choice(SOBRENOMES)
    
    return f"{primeiro} {sobrenome1} {sobrenome2}"

def gerar_primeiro_nome(genero=None):
    if genero is None:
        genero = random.choice(['M', 'F'])
    
    if genero == 'M':
        return random.choice(PRIMEIROS_NOMES_M)
    else:
        return random.choice(PRIMEIROS_NOMES_F)

def gerar_sobrenome():
    return random.choice(SOBRENOMES)

def gerar_nome_usuario(nome=None, sobrenome=None, adicionar_numero=True):
    if nome is None:
        nome = gerar_primeiro_nome().lower()
    else:
        nome = nome.lower()
    
    if sobrenome is None:
        sobrenome = gerar_sobrenome().lower()
    else:
        sobrenome = sobrenome.lower()
    
    formatos = [
        f"{nome}.{sobrenome}",
        f"{nome}{sobrenome}",
        f"{nome}_{sobrenome}",
        f"{nome}{sobrenome[0]}",
        f"{nome}_{sobrenome}_{random.choice(['br', 'pt', 'sp', 'rio'])}",
    ]
    
    username = random.choice(formatos)
    
    if adicionar_numero:
        numero = random.randint(1, 999)
        username = f"{username}{numero}"
    
    return username
