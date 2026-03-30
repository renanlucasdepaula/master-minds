import random
import re

# ==================== BIOS POR CATEGORIA ====================

BIOS_FUTEBOL_CORINTHIANS = [
    "🦅 100% Corinthians | Fiel até o fim!",
    "Aqui é Corinthians! ⚫⚪ | Louco por ti, Timão.",
    "Corinthiano roxo | Minha vida, meu amor.",
    "Timão na veia | Vai, Corinthians!",
    "Corinthians desde criancinha | Respeita as minas e o Timão.",
]

BIOS_FUTEBOL_FLAMENGO = [
    "🔴⚫ Mengão! | Uma vez Flamengo, sempre Flamengo.",
    "Isso aqui é Flamengo! | Raça, Amor e Paixão.",
    "Flamenguista de coração | Onde houver Manto, haverá um rubro-negro.",
    "Nação Rubro-Negra | Pra cima deles, Flamengo!",
    "Meu amor é o Flamengo | SRN.",
]

BIOS_FUTEBOL_PALMEIRAS = [
    "💚 Palmeiras! | Avanti Palestra!",
    "Verdão na alma | Família Palmeiras.",
    "Palmeirense fanático | Meu time, minha vida.",
    "Decacampeão | Porco sim, e daí?",
    "Palmeiras desde sempre | A história que ninguém apaga.",
]

BIOS_FUTEBOL_SAO_PAULO = [
    "🇾🇪 Tricolor! | Onde a moeda cai em pé.",
    "São Paulino com orgulho | Meu amor, meu São Paulo.",
    "Clube da Fé | Salve o Tricolor Paulista.",
    "Soberano | Raiz tricolor.",
    "São Paulo FC | Três cores, uma paixão.",
]

BIOS_FUTEBOL_VASCO = [
    "✠ Vasco da Gama | O Gigante da Colina.",
    "Vascão! | Meu amor, minha cruz de malta.",
    "Vasco por amor | A história mais bonita.",
    "Cruzmaltino | Contra tudo e contra todos.",
    "Vasco é paixão | Sempre ao seu lado.",
]

BIOS_FUTEBOL_GREMIO = [
    "🇪🇪 Grêmio! | Imortal Tricolor.",
    "Gremista de alma | Onde a alma encontra a paixão.",
    "Rei de Copas | Grêmio, meu amor.",
    "Pra sempre Grêmio | Dale, Grêmio!",
    "Grêmio na veia | Tricolor dos Pampas.",
]

BIOS_FUTEBOL_INTER = [
    "🇦🇹 Colorado! | O Campeão de Tudo.",
    "Inter, minha vida | Nada vai nos separar.",
    "Feito de paixão | Colorado desde sempre.",
    "Gigante da Beira-Rio | Vamo, Inter!",
    "Internacional | Onde a emoção mora.",
]

BIOS_FUTEBOL_OUTROS = [
    "⚽ Amante do futebol | A bola é redonda.",
    "Futebol raiz | Campo de terra, raça pura.",
    "⚽ Bola na rede é gol | Vida de atleta.",
    "🏟️ Futebol é religião | Estádio é templo.",
    "Bola no pé, coração na camisa | ⚽",
    "⚽ Futebol e cerveja | Fim de semana perfeito.",
    "Pelé eterno | ⚽ O Rei do futebol.",
    "Futebol de várzea | Raiz brasileira ⚽",
    "⚽ Várzea raiz | Resenha e futebol.",
    "🏟️ Arena é meu lar | Futebol na alma.",
]

BIOS_FRASE_IMPACTO = [
    "Vivendo e aprendendo.",
    "Seja a mudança que você quer ver.",
    "A vida é um sopro.",
    "Menos rotina, mais roteiros.",
    "Colecionando momentos, não coisas.",
    "Em busca da minha melhor versão.",
    "Acredite nos seus sonhos.",
    "Seja luz por onde for.",
    "O essencial é invisível aos olhos.",
    "Gratidão sempre.",
    "Um dia de cada vez.",
    "Minha própria inspiração.",
    "A felicidade mora no agora.",
    "Simplifique.",
    "Viva intensamente.",
    "A vida é arte.",
    "Seja você, todos os outros já existem.",
    "Cresça com cada desafio.",
    "Faça mais do que te faz feliz.",
    "O universo conspira a favor.",
    "Paz e bem.",
    "Respire fundo e siga.",
    "Acreditar é o primeiro passo.",
    "O futuro é agora.",
    "Sonhe alto.",
    "Seja a sua própria âncora.",
    "A vida é uma viagem.",
    "Sorria mais.",
    "Deixe fluir.",
    "Onde a alma encontra a paz.",
    "✨ Vivendo, não apenas existindo.",
    "Cada dia uma nova chance.",
    "A simplicidade é a última sofisticação.",
    "Menos é mais.",
    "Projetar é prever.",
    "A beleza está nos detalhes.",
    "Viver é a coisa mais rara do mundo.",
    "A esperança é a última que morre.",
    "Não espere pelo momento, crie-o.",
    "A gentileza é a linguagem que os surdos podem ouvir.",
]

BIOS_RELIGIAO = [
    "🙏 Grato a Deus por tudo.",
    "Deus no comando sempre.",
    "Fé inabalável.",
    "Abençoado(a) por Deus.",
    "Em Cristo, sou mais que vencedor(a).",
    "A fé move montanhas.",
    "Oração e café.",
    "Guiado(a) pela luz divina.",
    "Jesus é o caminho.",
    "Servindo a Deus com alegria.",
    "Protegido(a) pela fé.",
    "A graça me basta.",
    "Meu refúgio é o Senhor.",
    "Espiritualidade em cada passo.",
    "Conectado(a) com o divino.",
    "🙏 Fé em Deus acima de tudo.",
    "Deus é fiel.",
    "Cristão de coração.",
    "A Bíblia é meu guia.",
    "O Senhor é meu pastor.",
]

BIOS_HOBBIES = [
    "🎮 Gamer de coração | Jogando a vida real.",
    "Apaixonado(a) por livros 📚 | Um mundo em cada página.",
    "🎶 Música na alma | Vivendo em ritmo próprio.",
    "Viajar é preciso ✈️ | Colecionando carimbos no passaporte.",
    "🏋️‍♀️ Foco na academia | Mente sã, corpo são.",
    "Amante da natureza 🌳 | Trilhas e cachoeiras.",
    "🎬 Cinefilia e pipoca | Um filme por dia.",
    "Cozinheiro(a) de mão cheia 👨‍🍳 | Comida afetiva.",
    "📸 Fotografia é arte | Capturando a beleza do mundo.",
    "Apaixonado(a) por carros 🚗 | Velocidade na veia.",
    "🐶 Amante de pets | Meu melhor amigo tem 4 patas.",
    "Café e boa conversa ☕ | Momentos simples.",
    "Esportista nato(a) 🏃‍♀️ | Superando limites.",
    "Amante de séries e filmes 📺 | Maratona sem fim.",
    "🎨 Arte em cada detalhe | Criando meu próprio mundo.",
    "Plantas e jardinagem 🪴 | Conectado(a) com a terra.",
    "Tecnologia e inovação 💻 | Sempre aprendendo.",
    "Aventuras e adrenalina ⛰️ | Explorando o desconhecido.",
    "Leitor(a) compulsivo(a) 📖 | Conhecimento é poder.",
    "Apaixonado(a) por games retrô 👾 | Nostalgia pura.",
    "🎵 Tocando violão | Acordes da vida.",
    "🏄 Surf é vida | Onda boa não espera.",
    "🎣 Pescar é terapia | Silêncio e natureza.",
    "🎮 PlayStation > Xbox | Sem discussão.",
    "🎵 Spotify é meu melhor amigo | Playlist infinita.",
    "🏋️ Malhar é rotina | Dia de treino é dia santo.",
    "📷 Vida atrás da lente | Cada click uma história.",
    "🛵 Motoqueiro(a) de coração | Vida sobre duas rodas.",
    "🎭 Teatro é paixão | Viver outras vidas.",
    "🎨 Desenhar é meu escape | Arte em tudo.",
]

BIOS_VIBE = [
    "Vibes positivas apenas ✨.",
    "Paz, amor e café.",
    "Menina/Menino dos olhos de Deus.",
    "Alma leve, coração grato.",
    "Vivendo meu próprio conto de fadas.",
    "A vida é uma festa.",
    "Descomplicando a vida.",
    "Simplicidade é a chave.",
    "Em constante evolução.",
    "Apenas boas energias.",
    "Autêntico(a) por natureza.",
    "Livre para ser quem eu quiser.",
    "Sonhador(a) com os pés no chão.",
    "Espalhando amor por aí.",
    "A vida é bela.",
    "Sem pressa, sem pausa.",
    "Otimismo sempre.",
    "Acredite no poder do recomeço.",
    "Seja a sua melhor versão.",
    "A vida acontece agora.",
    "Colecionador(a) de sorrisos.",
    "Leve a vida leve.",
    "A magia está nos detalhes.",
    "Vivendo intensamente cada segundo.",
    "A vida é um presente.",
    "Apenas boas vibrações.",
    "Em busca da felicidade.",
    "Onde a alma encontra a liberdade.",
    "A vida é uma canção.",
    "Sorriso no rosto e fé no coração.",
    "✨ Energia boa, vida boa.",
    "Flow de vida.",
    "Vibes & tal.",
    "Alma de artista.",
    "Coração de criança.",
    "Mente livre, alma leve.",
    "Vivendo em modo avião.",
    "Sorriso largo, alma leve.",
    "Faz o que te faz feliz.",
    "A vida é onda, surfá-la.",
]

BIOS_LOCALIZACAO = [
    "📍 011 | São Paulo raiz.",
    "Cria de BH | Minas Gerais.",
    "📍 021 | Carioca da gema.",
    "Nordestino(a) com orgulho | Sol na alma.",
    "Gaúcho(a) tchê! | Tradição e chimarrão.",
    "Paranaense com sotaque | Da terra do pinhão.",
    "Baiano(a) arretado(a) | Axé e alegria.",
    "De Brasília para o mundo | Capital do Brasil.",
    "Catarinense de coração | Praias e montanhas.",
    "Mato-grossense | Pantanal na veia.",
    "📍 031 | BH, cidade de ladeira.",
    "📍 071 | Salvador, berço do axé.",
    "📍 041 | Curitiba, frio e bom.",
    "📍 051 | Porto Alegre, gaúcho raiz.",
    "📍 081 | Recife, Nordeste forte.",
    "📍 085 | Fortaleza, sol e mar.",
    "📍 061 | Brasília, coração do Brasil.",
    "📍 048 | Floripa, ilha da magia.",
    "Interiorano(a) de coração | Cidade pequena, sonhos grandes.",
    "Do interior pro mundo | 📍 Brasil.",
]

BIOS_ENGRACADAS = [
    "Sobrevivendo um café de cada vez.",
    "Minha vida é uma comédia romântica, só falta a comédia.",
    "Eu sou o que sou, e se não gostou, problema seu.",
    "Faço dieta de segunda a segunda... de manhã.",
    "Em um relacionamento sério com a minha cama.",
    "A vida é curta demais pra não comer pizza.",
    "Eu não sou preguiçoso(a), estou em modo de economia de energia.",
    "Apenas um(a) humano(a) tentando ser menos humano(a).",
    "Minha terapia é viajar.",
    "A vida é melhor com risadas.",
    "😂 Só vim pelo open bar.",
    "Procrastino, logo existo.",
    "Google é meu melhor amigo.",
    "Nasci para ser estrela, mas estou no modo lâmpada.",
    "Viciado(a) em dormir | Zzz.",
    "Eu tento, mas o sofá é mais forte.",
    "Minha dieta começa amanhã, sempre amanhã.",
    "Se fosse fácil, não teria graça.",
    "Eu não durmo, eu faço reboot.",
    "Sem café eu sou um(a) monstro(a).",
]

BIOS_FAMILIA = [
    "👨‍👩‍👧‍👦 Família: meu porto seguro.",
    "Base forte | Amor que não se mede.",
    "Meus amigos, minha família.",
    "Gratidão pela minha família.",
    "Rodeado(a) de amor.",
    "Família em primeiro lugar.",
    "A vida é melhor com quem amamos.",
    "Meus amores.",
    "Conexão de alma.",
    "Amigos para sempre.",
    "❤️ Amor de mãe/pai.",
    "Filho(a) orgulhoso(a).",
    "Família é tudo de bom.",
    "Unidos somos mais fortes.",
    "❤️ Meus pais são meus heróis.",
]

BIOS_CRIATIVAS = [
    "Desenhando meu próprio caminho.",
    "Criador(a) de realidades.",
    "Onde a imaginação não tem limites.",
    "Mente curiosa, alma livre.",
    "Transformando ideias em arte.",
    "Fora da caixa.",
    "Um toque de magia em cada dia.",
    "Escrevendo minha própria história.",
    "A vida é uma tela em branco.",
    "Explorando o desconhecido.",
    "🎨 Criatividade sem limites.",
    "Artista em construção.",
    "Criando o impossível.",
    "Mente visionária.",
    "Inovação é meu sobrenome.",
]

BIOS_PETS = [
    "🐾 Mãe/Pai de pet.",
    "Meu cachorro/gato é minha vida.",
    "Amante de todos os animais.",
    "Resgatando e amando.",
    "Lambeijos e ronronares.",
    "🐾 Dog mom/dad com orgulho.",
    "Meu melhor amigo tem 4 patas.",
    "Adoção é amor.",
    "Pet é família.",
    "🐾 Vida de tutor(a) dedicado(a).",
]

BIOS_CAFE_COMIDA = [
    "☕ Viciado(a) em café.",
    "Comida é amor.",
    "Doce ou salgado? Os dois!",
    "Explorador(a) gastronômico(a).",
    "A vida é muito curta para café ruim.",
    "☕ Café forte, dia forte.",
    "Pão de queijo é vida.",
    "Churrasco no fds é lei.",
    "🍕 Pizza é sempre a resposta.",
    "Cozinhar é amar.",
]

BIOS_NATUREZA = [
    "☀️ Amante do sol e do mar.",
    "Conectado(a) com a natureza.",
    "Aventura ao ar livre.",
    "Paz na montanha.",
    "Energia da floresta.",
    "🌿 Vida sustentável.",
    "Pé na terra, cabeça nas nuvens.",
    "Natureza é meu refúgio.",
    "🌊 Alma de mar.",
    "Trilhas e cachoeiras são meu rolê.",
]

BIOS_CONHECIMENTO = [
    "📚 Em constante aprendizado.",
    "Conhecimento é poder.",
    "Mente aberta, coração curioso.",
    "Estudante da vida.",
    "Sempre em busca de mais.",
    "📖 Ler é viajar sem sair do lugar.",
    "Saber é a maior riqueza.",
    "Cientista da vida.",
    "📚 Um livro por mês.",
    "Aprendizado todo dia.",
]

BIOS_BEM_ESTAR = [
    "🧘‍♀️ Equilíbrio e bem-estar.",
    "Saúde em primeiro lugar.",
    "Mente e corpo em harmonia.",
    "Cuidando de mim.",
    "Vida saudável e feliz.",
    "💪 Mente são, corpo são.",
    "Autoestima em dia.",
    "🧘 Yoga é meu equilíbrio.",
    "Bem-estar é prioridade.",
    "Cuidar de si é o primeiro passo.",
]

BIOS_VIAGENS = [
    "✈️ Cidadão(ã) do mundo.",
    "Explorando novas culturas.",
    "Viajar é viver.",
    "Aventuras pelo mundo.",
    "Colecionando memórias de viagem.",
    "🌎 O mundo é meu destino.",
    "Passaporte cheio, coração cheio.",
    "Próxima parada: desconhecido.",
    "✈️ Viajar é meu vício.",
    "Mochila nas costas, mundo pela frente.",
]

BIOS_MUSICA = [
    "🎵 Música na alma | Rock n' Roll.",
    "🎧 Playlists infinitas | Spotify on.",
    "🎵 Cantando a vida.",
    "🎸 Guitarra na mão, atitude no peito.",
    "Sertanejo na veia 🎶.",
    "🎵 Funk é cultura.",
    "🎧 R&B, soul e boas vibes.",
    "MPB é poesia 🎵.",
    "🎵 O som cura a alma.",
    "🎧 Música é minha terapia.",
]

BIOS_GAMER = [
    "🎮 Gamer de carteirinha.",
    "🕹️ GG sempre.",
    "🎮 Console life.",
    "🖥️ PC master race.",
    "🎮 Jogando desde sempre.",
    "🕹️ Retro gamer.",
    "🎮 Stream life | Twitch.",
    "🏆 Ranked é vida.",
    "🎮 Games > tudo.",
    "🕹️ Um jogo por vez.",
]

SIGNOS = [
    ('♈', 'Áries'), ('♉', 'Touro'), ('♊', 'Gêmeos'), ('♋', 'Câncer'),
    ('♌', 'Leão'), ('♍', 'Virgem'), ('♎', 'Libra'), ('♏', 'Escorpião'),
    ('♐', 'Sagitário'), ('♑', 'Capricórnio'), ('♒', 'Aquário'), ('♓', 'Peixes'),
]

EMOJIS_IDADE = ['✨', '🔥', '💚', '🖤', '💀', '⚡', '🌊', '🌿', '💫', '🌙', '❤️', '👊']

BIOS_IDADE_SIGNO_FIXAS = [
    "23 ♊",
    "19 ♏ 🔥",
    "25 ♓ 💚",
    "21 ♒ ✨",
    "27 ♌",
    "22 ♐ 🖤",
    "20 ♋ 💫",
    "24 ♉ ⚡",
    "18 ♈ 🔥",
    "26 ♍ 🌿",
    "anos, ♊",
    "anos, ♏",
    "anos, ♌ 🔥",
    "anos, ♓ 💚",
    "anos, ♒ ✨",
]

def gerar_bio_idade_signo():
    idade = random.randint(18, 35)
    emoji_signo, nome_signo = random.choice(SIGNOS)
    emoji_extra = random.choice(EMOJIS_IDADE)

    formatos = [
        f"{idade} {emoji_signo}",
        f"{idade} {emoji_signo} {emoji_extra}",
        f"{idade} anos, {emoji_signo.lower()}",
        f"{idade} anos, {emoji_signo} {emoji_extra}",
        f"{idade} | {nome_signo}",
        f"{idade} | {emoji_signo} {emoji_extra}",
        f"{emoji_signo} {idade} {emoji_extra}",
        f"{idade} {emoji_signo}",
    ]
    return random.choice(formatos)


# ==================== BIOS REAIS / AUTÊNTICAS ====================

BIOS_REAIS = [
    "Sou uma mulher feliz com meu marido e meus filhos. Amo vcs ❤️",
    "Canceriana ♋ Flamengo ❤️🖤 Paulista - São Simão 🌄 Angra dos Reis - RJ 🏖️",
    "De bem com a vida 🙏💚❤️",
    "Pedagogia | Crossfit | Kickboxing | SPFC ❤️❤️",
    "Professora de História. Educadora. Rede Municipal S.C.C - PE.",
    "Toda vez que choveu, parou! 🤞🍀✨👩🏻‍❤️‍👨🏻🌵🇧🇷🍫💉☕️🐾🦂🪬",
    "BA/MG Deus acima de tudo 🙏 Flamengo 🖤❤️ Solteiro",
    "Guararema-SP Filha da Imaculada 🤍🥰",
    "A minha estrutura é a fé. 🤍",
    "Mãe de 2 Príncipes Pedro Miguel💚 Lucas Gabriel💙",
    "Quem se define, se limita. Recomeçar é difícil, mas é necessário, então viva um dia de cada vez.",
    "⚗️ Eng. Mecânico • 👨🏻‍💼 Adm. ☀️ Praia • ♑️ Soli Deo Gloria ✝️",
    "Engenheira agrônoma! 👩🏻‍🌾🌾 Mamãe 🩵🩷 Cristã ✝️🤍",
    "📍RJ | 💢CRVG ⚙️ Eng. Mecânico • ☀️ Praia • ♑️ Soli Deo Gloria ✝️",
    "24 | 📍PE | Cirurgiã-Dentista ⚕️ Especializando em Ortodontia 🎓",
    "Consagre ao Senhor tudo o que você faz, e os seus planos serão bem-sucedidos. (Pr 16:12)",
    "Romano 12:12 💒🛐 De tradições e glórias mil 🦅🖤🤍",
    "Educação física 6/8 Santa Catarina @corinthians",
    "O que vem de Deus trás paz 🥰 Apaixonada por fotos 🚶‍♀️ Grata por tudo Deus ❤",
    "Que seja feita a tua vontade Deus 🙏❤ Coberta pelo sangue de Jesus 🙏",
    "Uma mulher forte e resiliente! 💫 Mãe do príncipe Gustavo & empreendedora. 📍 Cairu - BA",
    "Conheça a minha loja: @modas.ofc 🛍️",
    "— 1 Samuel 7:12 Uma mulher forte e resiliente! 💫",
    "23 ♋ | Cristã ✝️🤍 | Mãe do Pedro 💙 | SPFC ❤️",
    "18 | Solteiro | Deus no comando 🙏 | Palmeirense 💚",
    "Flamenguista e mãe de pet 🐕 | RJ 🏖️ | De bem com a vida",
    "Canceriana ♋ | Música na alma 🎵 | Amor é o que importa ❤️",
    "Leão ♌ | Engenheiro | BH 📍 | Cruzeiro 💙 | Família é tudo",
    "Virgem ♍ | Fotógrafa 📸 | SP 011 | Corinthians 🦅",
    "Capricórnio ♑ | Chef 👨‍🍳 | RJ 021 | Vasco ✠",
    "Áries ♈ | Designer 🎨 | Curitiba 📍 | Grêmio 🇪🇪",
    "Gêmeos ♊ | Advogada ⚖️ | Salvador 📍 | Bahia 💙",
    "Touro ♉ | Enfermeira 💉 | Recife 📍 | Sport 🦁",
]

BIOS_PERFIL_COMPLETO = [
    "📍{cidade} | {signo} {emoji_signo}\n{profissao} ⚕️\n{frase_religiosa}\n{time}",
    "{signo} {emoji_signo} | {estado_civil}\n{profissao}\n{cidade} 📍",
    "{idade} | {signo} {emoji_signo}\n{profissao} {emoji_profissao}\n{frase_biblica}\n{time} {emoji_time}",
    "{frase_impacto}\n{profissao}\n📍{cidade} | {estado}",
    "{cidade} 📍\n{signo} {emoji_signo} | {estado_civil}\n{frase_religiosa}🙏",
    "{profissao} {emoji_profissao}\n{hobby} | {cidade}\n{time} {emoji_time} ❤️",
    "{signo} {emoji_signo} {cidade}\n{estado_civil} | {frase_vida}\n{time} {emoji_time}",
    "✝️ {frase_religiosa}\n{profissao} | {cidade} 📍\n{estado_civil}",
    "{idade} | {cidade} 📍\n{signo} {emoji_signo}\n{profissao} {emoji_profissao}\n{frase_biblica}",
    "{cidade} - {estado} 📍\n{signo} {emoji_signo} | {time} {emoji_time}\n{frase_vida}",
]

PROFISSOES = [
    ('Professora de História', '📚'), ('Pedagoga', '📚'), ('Enfermeira', '💉'),
    ('Engenheira', '⚙️'), ('Advogada', '⚖️'), ('Médica', '⚕️'),
    ('Dentista', '🦷'), ('Designer', '🎨'), ('Fotógrafa', '📸'),
    ('Chef', '👨‍🍳'), ('Estudante de Direito', '⚖️'), ('Estudante de Medicina', '⚕️'),
    ('Estudante de Enfermagem', '💉'), ('Educadora Física', '💪'),
    ('Contadora', '📊'), ('Administradora', '👨‍💼'), ('Empreendedora', '💼'),
    ('Desenvolvedora', '💻'), ('Arquiteta', '🏗️'), ('Farmacêutica', '💊'),
    ('Psicóloga', '🧠'), ('Nutricionista', '🥗'), ('Veterinária', '🐾'),
    ('Jornalista', '📰'), ('Publicitária', '📢'), ('Manicure', '💅'),
    ('Cabeleireira', '💇'), ('Esteticista', '✨'), ('Atendente', '😊'),
    ('Caixa', '💳'), ('Auxiliar', '📋'), ('Recepcionista', '📞'),
    ('Secretária', '📝'), ('Garçonete', '🍽️'), ('Vendedora', '🛍️'),
    ('Marketing Digital', '📱'), ('Social Media', '📱'), ('Influencer', '✨'),
]

ESTADOS_CIVIS = [
    'Solteiro(a)', 'Casado(a)', 'Namorando 💕', 'Noiva',
    'Mãe de 1 filho(a)', 'Mãe de 2 filhos', 'Mãe de 3 filhos',
    'Pai de 1 filho(a)', 'Pai de 2 filhos',
    'Solteira curtindo', 'Em um relacionamento sério ❤️',
]

FRASES_RELIGIOSAS = [
    "Deus acima de tudo", "Fé em Deus acima de tudo",
    "Deus no comando", "Grato(a) a Deus por tudo",
    "A minha estrutura é a fé", "Guiado(a) pela fé",
    "Soli Deo Gloria", "Protegido(a) pela fé",
    "Jesus é o caminho", "Abençoado(a) por Deus",
    "O Senhor é meu pastor", "Coberto(a) pelo sangue de Jesus",
    "Que seja feita a tua vontade", "Entregue nas mãos de Deus",
    "Fé e oração", "Com Deus todas as coisas são possíveis",
]

FRASES_BIBLICAS = [
    "Consagre ao Senhor tudo o que você faz, e os seus planos serão bem-sucedidos. (Pr 16:12)",
    "Romano 12:12 💒🛐",
    "— 1 Samuel 7:12 Uma mulher forte e resiliente! 💫",
    "O que vem de Deus trás paz 🥰",
    "Amai-vos uns aos outros como eu vos amei. (João 13:34)",
    "Tudo posso naquele que me fortalece. (Filipenses 4:13)",
    "O Senhor é meu pastor, nada me faltará. (Salmo 23:1)",
    "Buscai primeiro o Reino de Deus. (Mateus 6:33)",
    "Não temas, porque eu sou contigo. (Isaías 41:10)",
    "Pois eu bem sei os planos que tenho para vocês. (Jeremias 29:11)",
]

FRASES_VIDA = [
    "De bem com a vida 🙏",
    "Vivendo e aprendendo",
    "Viva um dia de cada vez",
    "A vida é boa demais",
    "Gratidão sempre 🙏",
    "A vida é curta, sorria",
    "Colecionando momentos",
    "Fazendo o que amo",
    "Vivendo intensamente",
    "No meu tempo, no meu ritmo",
]

FRASES_IMPACTO = [
    "Quem se define, se limita.",
    "Recomeçar é difícil, mas é necessário.",
    "Toda vez que choveu, parou!",
    "Seja a mudança que você quer ver.",
    "Acredite nos seus sonhos.",
    "A vida é bela.",
    "Sorriso no rosto e fé no coração.",
]

TIMES_BIO = {
    'Flamengo': '🖤❤️', 'Corinthians': '🦅', 'Palmeiras': '💚',
    'São Paulo': '🏳️', 'Vasco': '✠', 'Grêmio': '🇪🇪',
    'Internacional': '🇦🇹', 'Santos': '🐟', 'Botafogo': '⚫⚪',
    'Fluminense': '💚❤️', 'Cruzeiro': '🦊', 'Atlético': '🐓',
    'Bahia': '🔵🔴', 'Sport': '🦁', 'Náutico': '🔴⚫',
}

ESTADOS_CIDADES = {
    'SP': ['São Paulo', 'Campinas', 'Santos', 'São Bernardo', 'Guarulhos', 'Osasco', 'São Simão'],
    'RJ': ['Rio de Janeiro', 'Niterói', 'Angra dos Reis', 'Petrópolis', 'Volta Redonda'],
    'MG': ['Belo Horizonte', 'Uberlândia', 'Contagem', 'Juiz de Fora', 'Betim'],
    'BA': ['Salvador', 'Feira de Santana', 'Vitória da Conquista', 'Camaçari', 'Cairu'],
    'PE': ['Recife', 'Jaboatão', 'Olinda', 'Caruaru', 'Petrolina'],
    'CE': ['Fortaleza', 'Caucaia', 'Juazeiro do Norte', 'Maracanaú'],
    'PR': ['Curitiba', 'Londrina', 'Maringá', 'Ponta Grossa', 'Cascavel'],
    'RS': ['Porto Alegre', 'Caxias do Sul', 'Pelotas', 'Canoas'],
    'SC': ['Florianópolis', 'Joinville', 'Blumenau', 'São José', 'Criciúma'],
    'GO': ['Goiânia', 'Aparecida de Goiânia', 'Anápolis'],
    'DF': ['Brasília', 'Taguatinga', 'Ceilândia'],
}


def gerar_bio_perfil():
    signo_emoji, signo_nome = random.choice(SIGNOS)
    profissao, emoji_prof = random.choice(PROFISSOES)
    estado = random.choice(list(ESTADOS_CIDADES.keys()))
    cidade = random.choice(ESTADOS_CIDADES[estado])
    time_nome = random.choice(list(TIMES_BIO.keys()))
    time_emoji = TIMES_BIO[time_nome]
    estado_civil = random.choice(ESTADOS_CIVIS)
    frase_rel = random.choice(FRASES_RELIGIOSAS)
    frase_bib = random.choice(FRASES_BIBLICAS)
    frase_vida = random.choice(FRASES_VIDA)
    frase_imp = random.choice(FRASES_IMPACTO)
    idade = random.randint(18, 40)
    hobby = random.choice([
        'Crossfit 💪', 'Academia 💪', 'Música 🎵', 'Fotografia 📸',
        'Leitura 📚', 'Praia 🏖️', 'Viajar ✈️', 'Culinária 👨‍🍳',
        'Dança 💃', 'Corrida 🏃', 'Yoga 🧘', 'Pintura 🎨',
    ])

    template = random.choice(BIOS_PERFIL_COMPLETO)
    bio = template.format(
        cidade=cidade, estado=estado, signo=signo_nome, emoji_signo=signo_emoji,
        profissao=profissao, emoji_profissao=emoji_prof, time=time_nome,
        emoji_time=time_emoji, estado_civil=estado_civil, frase_religiosa=frase_rel,
        frase_biblica=frase_bib, frase_vida=frase_vida, frase_impacto=frase_imp,
        idade=idade, hobby=hobby,
    )
    return bio


# ==================== MAPA DE CATEGORIAS ====================

CATEGORIAS_BIOS = {
    'Futebol': {
        'subcategorias': {
            'Corinthians': BIOS_FUTEBOL_CORINTHIANS,
            'Flamengo': BIOS_FUTEBOL_FLAMENGO,
            'Palmeiras': BIOS_FUTEBOL_PALMEIRAS,
            'São Paulo': BIOS_FUTEBOL_SAO_PAULO,
            'Vasco': BIOS_FUTEBOL_VASCO,
            'Grêmio': BIOS_FUTEBOL_GREMIO,
            'Internacional': BIOS_FUTEBOL_INTER,
            'Outros': BIOS_FUTEBOL_OUTROS,
        }
    },
    'Frases de Impacto': {
        'bios': BIOS_FRASE_IMPACTO
    },
    'Religião': {
        'bios': BIOS_RELIGIAO
    },
    'Hobbies': {
        'bios': BIOS_HOBBIES
    },
    'Vibe / Estilo': {
        'bios': BIOS_VIBE
    },
    'Localização': {
        'bios': BIOS_LOCALIZACAO
    },
    'Engraçadas': {
        'bios': BIOS_ENGRACADAS
    },
    'Família': {
        'bios': BIOS_FAMILIA
    },
    'Criativas': {
        'bios': BIOS_CRIATIVAS
    },
    'Pets': {
        'bios': BIOS_PETS
    },
    'Café / Comida': {
        'bios': BIOS_CAFE_COMIDA
    },
    'Natureza': {
        'bios': BIOS_NATUREZA
    },
    'Conhecimento': {
        'bios': BIOS_CONHECIMENTO
    },
    'Bem-Estar': {
        'bios': BIOS_BEM_ESTAR
    },
    'Viagens': {
        'bios': BIOS_VIAGENS
    },
    'Música': {
        'bios': BIOS_MUSICA
    },
    'Gamer': {
        'bios': BIOS_GAMER
    },
    'Idade / Signo': {
        'bios': BIOS_IDADE_SIGNO_FIXAS,
        'gerador': gerar_bio_idade_signo
    },
    'Bios Reais': {
        'bios': BIOS_REAIS
    },
    'Perfil Completo': {
        'bios': BIOS_PERFIL_COMPLETO,
        'gerador': gerar_bio_perfil
    },
}


def get_categorias():
    cats = {}
    for cat, dados in CATEGORIAS_BIOS.items():
        if 'subcategorias' in dados:
            cats[cat] = list(dados['subcategorias'].keys())
        else:
            cats[cat] = None
    return cats


def get_categorias_flat():
    return list(CATEGORIAS_BIOS.keys())


def _randomizar_case(bio):
    linhas = bio.split('\n')
    resultado = []
    for linha in linhas:
        if not linha.strip():
            resultado.append(linha)
            continue
        estilo = random.choice(['original', 'minuscula', 'original', 'maiuscula'])
        if estilo == 'minuscula' and linha[0].isalpha():
            linha = linha[0].lower() + linha[1:]
        elif estilo == 'maiuscula' and linha[0].isalpha():
            linha = linha[0].upper() + linha[1:]
        resultado.append(linha)
    return '\n'.join(resultado)


def gerar_bios(categoria=None, subcategoria=None, quantidade=5):
    pool = []
    geradores = []

    if categoria is None:
        for cat, dados in CATEGORIAS_BIOS.items():
            if 'subcategorias' in dados:
                for sub_bios in dados['subcategorias'].values():
                    pool.extend(sub_bios)
            elif 'bios' in dados:
                pool.extend(dados['bios'])
            if 'gerador' in dados:
                geradores.append(dados['gerador'])
    elif categoria in CATEGORIAS_BIOS:
        dados = CATEGORIAS_BIOS[categoria]
        if 'subcategorias' in dados:
            if subcategoria and subcategoria in dados['subcategorias']:
                pool = list(dados['subcategorias'][subcategoria])
            else:
                for sub_bios in dados['subcategorias'].values():
                    pool.extend(sub_bios)
        elif 'bios' in dados:
            pool = list(dados['bios'])
        if 'gerador' in dados:
            geradores.append(dados['gerador'])
    else:
        for cat, dados in CATEGORIAS_BIOS.items():
            if 'subcategorias' in dados:
                for sub_bios in dados['subcategorias'].values():
                    pool.extend(sub_bios)
            elif 'bios' in dados:
                pool.extend(dados['bios'])
            if 'gerador' in dados:
                geradores.append(dados['gerador'])

    for _ in range(quantidade):
        for g in geradores:
            pool.append(g())

    random.shuffle(pool)
    selecionadas = pool[:min(quantidade, len(pool))]
    return [_randomizar_case(bio) for bio in selecionadas]


# ==================== BIO POR PROMPT ESTRUTURADO ====================

VIBES = {
    'Maloqueiro/Raiz': {
        'emoji_set': ['🔥', '🖤', '💀', '😤', '👊', '🫡', '💯'],
        'estilo': 'raiz',
    },
    'Minimalista/Vibes': {
        'emoji_set': ['✨', '🌊', '🌿', '☁️', '🌙', '💫', '🕊️'],
        'estilo': 'minimalista',
    },
    'Rolezeiro': {
        'emoji_set': ['🎉', '🥳', '🍻', '🎶', '🕺', '💃', '🔊'],
        'estilo': 'rolezeiro',
    },
    'Família/Pé no chão': {
        'emoji_set': ['👨‍👩‍👧‍👦', '❤️', '🏡', '🙏', '☕', '🌿', '💚'],
        'estilo': 'familia',
    },
    'Esportivo': {
        'emoji_set': ['⚽', '🏀', '🏈', '🏃', '💪', '🏟️', '🏆'],
        'estilo': 'esportivo',
    },
    'Criativo/Artístico': {
        'emoji_set': ['🎨', '📸', '🎵', '🎬', '✍️', '🖌️', '🎭'],
        'estilo': 'criativo',
    },
}

EMOJI_PAIXAO = {
    'corinthians': '🦅', 'flamengo': '🔴⚫', 'palmeiras': '💚', 'são paulo': '🇾🇪',
    'santos': '🐟', 'vasco': '✠', 'grêmio': '🇪🇪', 'inter': '🇦🇹',
    'cruzeiro': '🦊', 'atlético': '🐓', 'botafogo': '⚫⚪',
    'deus': '🙏', 'jesus': '🙏', 'grato a deus': '🙏', 'fé': '🙏',
    'fusca': '🚗', 'carro': '🏎️', 'moto': '🏍️',
    'rock': '🎸', 'sertanejo': '🤠', 'rap': '🎤', 'funk': '🔊',
    'família': '👨‍👩‍👧‍👦', 'familia': '👨‍👩‍👧‍👦',
    'natureza': '🌿', 'sustentabilidade': '🌱',
}

EMOJI_HOBBY = {
    'futebol': '⚽', 'churrasco': '🔥', 'cerveja': '🍺', 'games': '🎮',
    'gamer': '🎮', 'academia': '💪', 'musculação': '💪', 'fitness': '💪',
    'viajar': '✈️', 'viagem': '✈️', 'praia': '🏖️', 'surf': '🏄',
    'fotografia': '📸', 'foto': '📸', 'música': '🎵', 'musica': '🎵',
    'dança': '💃', 'corrida': '🏃', 'ciclismo': '🚴', 'skate': '🛹',
    'pescar': '🎣', 'café': '☕', 'cozinhar': '👨‍🍳', 'comida': '🍕',
    'netflix': '🍿', 'séries': '🍿', 'filmes': '🎬', 'cinema': '🎬',
    'livro': '📚', 'ler': '📚', 'leitura': '📚', 'pintar': '🎨',
    'desenhar': '🎨', 'tatuagem': '🖋️', 'cachorro': '🐕', 'gato': '🐱',
    'pets': '🐾', 'animais': '🐾', 'yoga': '🧘', 'meditação': '🧘',
    'pilates': '🧘', 'esporte': '🏆', 'basquete': '🏀', 'vôlei': '🏐',
    'natação': '🏊', 'trilha': '🥾', 'natureza': '🌿', 'acampar': '⛺',
    'festa': '🎉', 'balada': '🕺', 'pagode': '🎶', 'violão': '🎸',
    'guitarra': '🎸', 'bateria': '🥁', 'canto': '🎤',
}

CIDADES_DDD = {
    'rio': '021', 'rj': '021', 'carioca': '021',
    'são paulo': '011', 'sp': '011', 'paulista': '011', '011': '011',
    'belo horizonte': '031', 'bh': '031', '031': '031',
    'salvador': '071', 'ba': '071', 'baiano': '071', '071': '071',
    'recife': '081', 'pe': '081', '081': '081',
    'curitiba': '041', 'pr': '041', '041': '041',
    'porto alegre': '051', 'rs': '051', 'gaúcho': '051', '051': '051',
    'brasília': '061', 'df': '061', '061': '061',
    'fortaleza': '085', 'ce': '085', '085': '085',
    'manaus': '092', 'am': '092',
    'florianópolis': '048', 'sc': '048',
    'goiânia': '062', 'go': '062',
    'campinas': '019',
}

NOMES_CIDADES = {
    '011': 'São Paulo', '021': 'Rio de Janeiro', '031': 'Belo Horizonte',
    '041': 'Curitiba', '051': 'Porto Alegre', '061': 'Brasília',
    '071': 'Salvador', '081': 'Recife', '085': 'Fortaleza',
    '092': 'Manaus', '048': 'Florianópolis', '062': 'Goiânia',
    '019': 'Campinas',
}

TIMES = {
    'corinthians': {'emoji': '🦅', 'apelidos': ['Timão', 'Corinthians pra sempre', 'Vai Corinthians']},
    'flamengo': {'emoji': '🔴⚫', 'apelidos': ['Mengão', 'Nação', 'Sou Mengão']},
    'palmeiras': {'emoji': '💚', 'apelidos': ['Verdão', 'Avanti Palestra', 'Palmeiras']},
    'são paulo': {'emoji': '🇾🇪', 'apelidos': ['Tricolor', 'SPFC', 'São Paulo']},
    'santos': {'emoji': '🐟', 'apelidos': ['Peixe', 'Santos FC', 'Pra sempre Santos']},
    'vasco': {'emoji': '✠', 'apelidos': ['Gigante da Colina', 'Vasco', 'Sou Vascaíno']},
    'grêmio': {'emoji': '🇪🇪', 'apelidos': ['Imortal', 'Grêmio', 'Até a morte Grêmio']},
    'inter': {'emoji': '🇦🇹', 'apelidos': ['Colorado', 'Inter', 'Orgulho de ser Colorado']},
    'cruzeiro': {'emoji': '🦊', 'apelidos': ['Raposa', 'Cruzeiro', 'Cruzeiro sempre']},
    'atlético': {'emoji': '🐓', 'apelidos': ['Galo', 'Atlético', 'Rumo ao topo']},
}


def _detectar_emoji_paixao(paixao):
    paixao_lower = paixao.lower().strip()
    for palavra, emoji in EMOJI_PAIXAO.items():
        if palavra in paixao_lower:
            return emoji
    return '💚'


def _detectar_time(paixao):
    paixao_lower = paixao.lower().strip()
    for time, dados in TIMES.items():
        if time in paixao_lower:
            return time, dados
    return None, None


def _processar_hobbies(hobbies_str):
    if not hobbies_str:
        return []
    partes = [h.strip() for h in hobbies_str.replace(',', ' e ').split(' e ') if h.strip()]
    resultado = []
    for hobby in partes:
        hobby_lower = hobby.lower()
        emoji = None
        for palavra, em in EMOJI_HOBBY.items():
            if palavra in hobby_lower:
                emoji = em
                break
        resultado.append({'texto': hobby, 'emoji': emoji or '✨'})
    return resultado


def _detectar_ddd(cidade_str):
    if not cidade_str:
        return None
    cidade_lower = cidade_str.lower().strip()
    if re.match(r'^\d{3}$', cidade_str.strip()):
        return cidade_str.strip()
    for palavra, ddd in CIDADES_DDD.items():
        if palavra in cidade_lower:
            return ddd
    return None


def get_vibes():
    return list(VIBES.keys())


def gerar_bio_prompt(paixao='', hobbies='', frase='', vibe='Minimalista/Vibes', cidade=''):
    bios = []

    emoji_paixao = _detectar_emoji_paixao(paixao) if paixao else ''
    time_nome, time_dados = _detectar_time(paixao)
    hobbies_lista = _processar_hobbies(hobbies)
    ddd = _detectar_ddd(cidade)
    vibe_dados = VIBES.get(vibe, VIBES['Minimalista/Vibes'])
    estilo = vibe_dados['estilo']

    tem_frase = frase and frase.strip()
    tem_paixao = paixao and paixao.strip()
    tem_hobbies = len(hobbies_lista) > 0
    tem_cidade = ddd or (cidade and cidade.strip())

    def _gerar_emoji_vibe():
        return random.choice(vibe_dados['emoji_set'])

    # BIO 1: Só frase de impacto
    bio1 = []
    if tem_frase:
        bio1.append(f'{_gerar_emoji_vibe()} {frase.strip()}')
    elif tem_paixao:
        bio1.append(f'{emoji_paixao} {paixao.strip()}')
    if tem_cidade:
        bio1.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    if not bio1:
        bio1.append(f'{_gerar_emoji_vibe()} Vivendo do meu jeito')
    bios.append('\n'.join(bio1))

    # BIO 2: Time/paixão em destaque
    if time_nome and time_dados:
        bio2 = [f'{time_dados["emoji"]} {paixao.strip()}']
        if tem_frase:
            bio2.append(f'🏟️ {frase.strip()}')
        if tem_hobbies:
            h = hobbies_lista[0]
            bio2.append(f'{h["emoji"]} {h["texto"]}')
        if tem_cidade:
            bio2.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
        bios.append('\n'.join(bio2))
    elif tem_paixao and tem_hobbies:
        bio2 = [f'{emoji_paixao} {paixao.strip()}']
        for h in hobbies_lista[:2]:
            bio2.append(f'{h["emoji"]} {h["texto"]}')
        if tem_cidade:
            bio2.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
        bios.append('\n'.join(bio2))

    # BIO 3: Mix de tudo
    bio3 = []
    if tem_paixao:
        if time_nome and time_dados:
            bio3.append(f'{time_dados["emoji"]} {random.choice(time_dados["apelidos"])}')
        else:
            bio3.append(f'{emoji_paixao} {paixao.strip()}')
    for h in hobbies_lista[:2]:
        bio3.append(f'{h["emoji"]} {h["texto"]}')
    if tem_frase:
        bio3.append(f'{_gerar_emoji_vibe()} {frase.strip()}')
    if tem_cidade:
        bio3.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    if bio3:
        bios.append('\n'.join(bio3))

    # BIO 4: Estilo vibe
    bio4 = []
    if estilo == 'raiz':
        if tem_paixao:
            bio4.append(f'🖤 {paixao.strip()}')
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_frase:
            bio4.append(f'💀 {frase.strip()}')
        if tem_cidade:
            bio4.append(f'📍 Cria de {cidade.strip()}' if not ddd else f'📍 {ddd}')
        bio4.append(random.choice(['💯 Tamo junto', '👊 Firmeza', '🫡 Na moral']))
    elif estilo == 'rolezeiro':
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_paixao:
            bio4.append(f'{emoji_paixao} {paixao.strip()}')
        if tem_frase:
            bio4.append(f'🎉 {frase.strip()}')
        if tem_cidade:
            bio4.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
        bio4.append(random.choice(['🔊 Partiu', '🥳 Bora', '🕺 Vem pro rolê']))
    elif estilo == 'familia':
        if tem_paixao:
            bio4.append(f'👨‍👩‍👧‍👦 {paixao.strip()}')
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_frase:
            bio4.append(f'❤️ {frase.strip()}')
        if tem_cidade:
            bio4.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    elif estilo == 'esportivo':
        if tem_paixao:
            if time_nome and time_dados:
                bio4.append(f'{time_dados["emoji"]} {random.choice(time_dados["apelidos"])}')
            else:
                bio4.append(f'🏆 {paixao.strip()}')
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_frase:
            bio4.append(f'💪 {frase.strip()}')
        if tem_cidade:
            bio4.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    elif estilo == 'criativo':
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_frase:
            bio4.append(f'🎨 {frase.strip()}')
        if tem_paixao:
            bio4.append(f'{emoji_paixao} {paixao.strip()}')
        if tem_cidade:
            bio4.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    else:
        if tem_frase:
            bio4.append(f'✨ {frase.strip()}')
        if tem_paixao:
            bio4.append(f'{emoji_paixao} {paixao.strip()}')
        for h in hobbies_lista[:2]:
            bio4.append(f'{h["emoji"]} {h["texto"]}')
        if tem_cidade:
            bio4.append(f'📍 {ddd}' if ddd else f'📍 {cidade.strip()}')
    if bio4:
        bios.append('\n'.join(bio4))

    # BIO 5: Mais completa
    bio5 = []
    if tem_paixao:
        if time_nome and time_dados:
            bio5.append(f'{time_dados["emoji"]} {paixao.strip()}')
        else:
            bio5.append(f'{emoji_paixao} {paixao.strip()}')
    for h in hobbies_lista[:3]:
        bio5.append(f'{h["emoji"]} {h["texto"]}')
    if tem_frase:
        bio5.append(f'{_gerar_emoji_vibe()} {frase.strip()}')
    if tem_cidade:
        if ddd:
            nc = NOMES_CIDADES.get(ddd, '')
            bio5.append(f'📍 {ddd} | {nc}' if nc else f'📍 {ddd}')
        else:
            bio5.append(f'📍 {cidade.strip()}')
    if bio5:
        bios.append('\n'.join(bio5))

    vistas = set()
    bios_unicas = []
    for b in bios:
        chave = b.strip()
        if chave and chave not in vistas:
            vistas.add(chave)
            bios_unicas.append(chave)

    return bios_unicas[:5]
