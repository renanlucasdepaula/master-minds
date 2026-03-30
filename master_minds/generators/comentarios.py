import random

def gerar_variacoes_comentario(comentario_base, quantidade=1):
    variacoes = []
    
    adverbios = ['muito', 'super', 'bastante', 'extremamente', 'realmente', 'demais', 'pra caramba', 'dms']
    emojis_basicos = ['😍', '🔥', '💯', '👏', '❤️', '🙌', '✨', '💪', '🤩', '😎', '🚀', '💜', '🧡', '💙']
    emojis_festa = ['🎉', '🎊', '🥳', '🎈', '🎆']
    emojis_amor = ['❤️', '💕', '💖', '💗', '😍', '🥰', '😘']
    emojis_bravo = ['😡', '🤬', '💢']
    
    emoji_choices = {
        'basico': emojis_basicos,
        'festa': emojis_festa,
        'amor': emojis_amor,
        'bravo': emojis_bravo
    }
    
    for _ in range(quantidade):
        comentario = comentario_base.strip()
        variacao = comentario
        
        rand = random.random()
        
        if rand < 0.3:
            emoji = random.choice(emojis_basicos)
            variacao = f"{comentario} {emoji}"
        elif rand < 0.5:
            adverbio = random.choice(adverbios)
            variacao = f"{comentario} {adverbio}!"
        elif rand < 0.7:
            emoji = random.choice(emojis_basicos)
            adverbio = random.choice(adverbios)
            variacao = f"{comentario} {adverbio} {emoji}"
        elif rand < 0.8:
            variacao = f"🔥 {comentario}"
        elif rand < 0.9:
            variacao = f"{comentario} 👏"
        
        if random.random() > 0.7:
            emoji_extra = random.choice(emojis_basicos)
            variacao = f"{variacao} {emoji_extra}"
        
        if random.random() > 0.8:
            pontos = random.choice(['!!', '!!!', '...', '😹'])
            variacao = f"{variacao} {pontos}"
        
        if random.random() > 0.85:
            inicio = random.choice(['KKK ', 'haha ', 'rsrs ', 'kkk '])
            variacao = inicio + variacao.lower()
        
        variacoes.append(variacao)
    
    return variacoes

def gerar_comentarios_lista(lista_base, quantidade_total):
    todos_comentarios = []
    
    while len(todos_comentarios) < quantidade_total:
        for comentario in lista_base:
            if len(todos_comentarios) >= quantidade_total:
                break
            variacao = random.choice(gerar_variacoes_comentario(comentario, 1))
            todos_comentarios.append(variacao)
    
    random.shuffle(todos_comentarios)
    return todos_comentarios[:quantidade_total]

def get_templates_comentarios():
    return {
        'elogio': [
            "Muito bom!",
            "Parabéns!",
            "Incrível!",
            "Amei!",
            "Show!",
            "Top!",
            "Perfeito!",
            "Maravilhoso!",
            "Excelente!",
            "Sensacional!"
        ],
        'curtida': [
            "Curti muito!",
            "Amei esse conteúdo!",
            "Adorei!",
            "Show de bola!",
            "Mandou muito!",
            "Perfeito!",
            "Ótimo trabalho!",
            "Parabéns pelo conteúdo!",
            "Incrível como sempre!",
            "Você é demais!"
        ],
        'motivacional': [
            "continue assim",
            "você consegue",
            "mantém o bom trabalho",
            "inspire-se sempre",
            "nunca desista",
            "vá atrás dos seus sonhos",
            "você é capaz",
            "força e foco",
            "o céu é o limite",
            "acredite em você"
        ],
        'curioso': [
            "como você faz?",
            "me ensina?",
            "pode explicar?",
            "qual o segredo?",
            "como chegou aí?",
            "quanto tempo demora?",
            "onde consigo?",
            "qual ferramenta?",
            "que programa usa?",
            "onde comprou?"
        ],
        'engajamento': [
            "me segue lá!",
            "vai lá no meu perfil!",
            "seguindo!",
            "conta nova vou seguir",
            "vou te seguir",
            "perfil top",
            "muito legal",
            "precisa de ajuda?",
            "posso ajudar em algo?",
            "vamos trocar ideias"
        ]
    }
