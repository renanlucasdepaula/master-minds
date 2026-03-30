import streamlit as st
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from master_minds.generators import (
    gerar_username_brasileiro,
    gerar_bios,
    gerar_bio_prompt,
    gerar_nome_completo,
    get_categorias,
    get_categorias_flat,
    get_vibes,
    gerar_username_personalizado,
    gerar_lista_usernames
)
from master_minds.generators.comentarios import (
    gerar_variacoes_comentario,
    gerar_comentarios_lista,
    get_templates_comentarios
)
from master_minds.utils import (
    carregar_contas,
    adicionar_conta,
    adicionar_contas_lote,
    atualizar_conta,
    excluir_conta,
    get_estatisticas,
    exportar_para_excel,
    gerar_template_excel,
    limpar_todas_contas
)

st.set_page_config(
    page_title="MASTER MINDS",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

CSS = """
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800&family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,FILL@wght,FILL@100..700,0..1&display=swap" rel="stylesheet">

<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;800&family=Manrope:wght@300;400;500;600;700;800&display=swap');
    
    :root {
        --primary: #c1fffe;
        --primary-container: #00ffff;
        --secondary: #ff51fa;
        --secondary-container: #a900a9;
        --tertiary: #8eff71;
        --background: #0e0e13;
        --surface: #0e0e13;
        --surface-container: #19191f;
        --surface-container-high: #1f1f26;
        --surface-container-highest: #25252c;
        --surface-bright: #2c2b33;
        --surface-dim: #0e0e13;
        --on-surface: #f8f5fd;
        --on-surface-variant: #acaab1;
        --outline: #76747b;
        --outline-variant: #48474d;
    }
    
    * {
        font-family: 'Manrope', sans-serif !important;
    }
    
    h1, h2, h3, h4, h5, h6, .font-headline, .section-title {
        font-family: 'Space Grotesk', sans-serif !important;
    }
    
    .stApp {
        background: var(--background);
        min-height: 100vh;
    }
    
    /* Neon Glow Effects */
    .neon-glow-cyan:hover {
        box-shadow: 0 0 15px rgba(0, 255, 255, 0.6);
    }
    
    .neon-glow-magenta:hover {
        box-shadow: 0 0 15px rgba(255, 81, 250, 0.6);
    }
    
    /* Cards */
    .card {
        background: var(--surface-container);
        border: 1px solid var(--outline-variant);
        border-radius: 16px;
        padding: 24px;
        transition: all 0.3s ease;
    }
    
    .card:hover {
        border-color: var(--primary-container);
        box-shadow: 0 8px 32px rgba(0, 255, 255, 0.1);
    }
    
    /* Stat Cards */
    .stat-card {
        background: var(--surface-container);
        border: 1px solid var(--outline-variant);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .stat-card.total { border-left: 3px solid var(--primary-container); }
    .stat-card.pending { border-left: 3px solid #f59e0b; }
    .stat-card.working { border-left: 3px solid #3b82f6; }
    .stat-card.done { border-left: 3px solid var(--tertiary); }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        font-family: 'Space Grotesk', sans-serif !important;
    }
    
    .stat-card.total .stat-number { color: var(--primary-container); }
    .stat-card.pending .stat-number { color: #f59e0b; }
    .stat-card.working .stat-number { color: #3b82f6; }
    .stat-card.done .stat-number { color: var(--tertiary); }
    
    .stat-label {
        color: var(--on-surface-variant);
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-top: 8px;
    }
    
    /* Título Principal */
    .main-title {
        font-size: 3rem;
        font-weight: 800;
        font-family: 'Space Grotesk', sans-serif !important;
        color: var(--primary-container);
        text-align: center;
        margin-bottom: 8px;
        letter-spacing: -0.02em;
        text-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
    }
    
    .main-subtitle {
        text-align: center;
        color: var(--on-surface-variant);
        font-size: 1rem;
        margin-bottom: 2rem;
    }
    
    /* Headers */
    .section-title {
        font-size: 1.25rem;
        font-weight: 800;
        font-family: 'Space Grotesk', sans-serif !important;
        color: var(--on-surface);
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 12px;
        letter-spacing: -0.01em;
    }
    
    .section-title::before {
        content: '';
        width: 4px;
        height: 20px;
        background: linear-gradient(180deg, var(--primary-container), var(--secondary));
        border-radius: 2px;
    }
    
    /* Buttons */
    .stButton > button {
        background: var(--primary-container);
        color: #003d3d !important;
        border: none;
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 700;
        font-size: 0.875rem;
        font-family: 'Space Grotesk', sans-serif !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: var(--primary);
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.5);
        transform: translateY(-1px);
    }
    
    .stButton > button[kind="secondary"] {
        background: transparent;
        border: 1px solid var(--outline-variant);
        color: var(--secondary) !important;
    }
    
    .stButton > button[kind="secondary"]:hover {
        border-color: var(--secondary);
        box-shadow: 0 0 15px rgba(255, 81, 250, 0.3);
    }
    
    /* Inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div {
        background: var(--surface-container) !important;
        border: 1px solid var(--outline-variant) !important;
        border-radius: 8px !important;
        color: var(--on-surface) !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary-container) !important;
        box-shadow: 0 0 0 2px rgba(0, 255, 255, 0.1) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: var(--surface-container);
        padding: 8px;
        border-radius: 12px;
        border: 1px solid var(--outline-variant);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        padding: 10px 16px;
        color: var(--on-surface-variant);
        font-weight: 600;
        font-family: 'Space Grotesk', sans-serif !important;
        text-transform: uppercase;
        font-size: 0.75rem;
        letter-spacing: 0.05em;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--primary-container) !important;
        color: #003d3d !important;
    }
    
    /* Progress */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--primary-container), var(--secondary), var(--tertiary)) !important;
        border-radius: 4px;
    }
    
    /* Dataframe */
    [data-testid="stDataFrame"] {
        background: var(--surface-container);
        border-radius: 12px;
        border: 1px solid var(--outline-variant);
    }
    
    /* Expanders */
    .streamlit-expanderHeader {
        background: var(--surface-container);
        border-radius: 8px;
        border: 1px solid var(--outline-variant);
        color: var(--on-surface);
    }
    
    /* Dividers */
    hr {
        border-color: var(--outline-variant);
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: var(--surface-container) !important;
        border-right: 1px solid var(--outline-variant);
    }
    
    /* Code blocks */
    .stCode {
        background: var(--surface-container-high) !important;
        border-radius: 8px;
        border: 1px solid var(--outline-variant);
    }
    
    /* Alerts */
    .stSuccess {
        background: rgba(142, 255, 113, 0.1);
        border: 1px solid rgba(142, 255, 113, 0.3);
        border-radius: 8px;
        color: var(--tertiary);
    }
    
    .stWarning {
        background: rgba(245, 158, 11, 0.1);
        border: 1px solid rgba(245, 158, 11, 0.3);
        border-radius: 8px;
        color: #f59e0b;
    }
    
    .stInfo {
        background: rgba(0, 255, 255, 0.1);
        border: 1px solid rgba(0, 255, 255, 0.3);
        border-radius: 8px;
        color: var(--primary-container);
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 4px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--background);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--outline-variant);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--primary-container);
    }
    
    /* MultiSelect */
    [data-baseweb="multiselect"] {
        background: var(--surface-container) !important;
    }
    
    /* Label */
    .stTextInput label, .stTextArea label, .stSelectbox label {
        color: var(--on-surface-variant) !important;
        font-weight: 600;
    }
    
    /* Info box styling */
    .info-box {
        background: var(--surface-container);
        border-left: 3px solid var(--primary-container);
        padding: 16px;
        border-radius: 8px;
    }
    
    /* Badge/Tag styling */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 4px;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .badge-primary {
        background: rgba(0, 255, 255, 0.1);
        color: var(--primary-container);
        border: 1px solid var(--primary-container);
    }
    
    .badge-secondary {
        background: rgba(255, 81, 250, 0.1);
        color: var(--secondary);
        border: 1px solid var(--secondary);
    }
    
    .badge-tertiary {
        background: rgba(142, 255, 113, 0.1);
        color: var(--tertiary);
        border: 1px solid var(--tertiary);
    }
    
    /* Material Symbols */
    .material-symbols-outlined {
        font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
    }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

st.markdown('<div class="main-title">⚡ MASTER MINDS</div>', unsafe_allow_html=True)
st.markdown('<div class="main-subtitle">Sistema de Organização e Automação de Contas</div>', unsafe_allow_html=True)

import random as rd

def humanizar_username(username_original):
    import random
    
    username = username_original.strip().lower()
    username_sem_numero = ''.join([c for c in username if not c.isdigit()])
    partes = username_sem_numero.replace('_', ' ').replace('.', ' ').split()
    
    primeiro = partes[0] if partes else "user"
    ultimo = partes[-1] if len(partes) > 1 else ""
    meio = partes[1] if len(partes) > 2 else ""
    
    sufixos_cidades = ['rj', 'sp', 'bh', 'rio', 'br', 'brasil', 'natal', 'poa']
    sufixos_naturais = [
        'ofc', 'real', 'original', 'raiz', 'braba', 'top',
        'cria', 'fi', 'vibes', 'life', 'daily', 'style', 'mood',
    ]
    prefixos = ['the', 'ofc', 'so', 'e', 'a', 'o', 'real', 'meu']
    
    sep = random.choice(['.', '_'])
    numeros = random.choice([
        '11', '21', '31', '41', '51', '61', '71', '81', '85',
        '99', '00', '01', '02', '03', '04', '05', '06', '07', '08', '09',
        '10', '12', '13', '14', '15', '16', '17', '18', '19', '20',
        '69', '77', '88',
    ])
    
    padroes = [
        f"{primeiro}{sep}{ultimo}" if ultimo else f"{primeiro}{sep}{random.choice(sufixos_naturais)}",
        f"{primeiro}{sep}{ultimo[0]}" if ultimo else f"{primeiro}{sep}{random.choice(sufixos_cidades)}",
        f"{primeiro}{sep}{random.choice(sufixos_cidades)}",
        f"{primeiro}{sep}{random.choice(sufixos_naturais)}",
        f"{random.choice(prefixos)}{sep}{primeiro}",
        f"{primeiro}{sep}{ultimo}{sep}{random.choice(['ofc', 'real', 'br'])}" if ultimo else f"{primeiro}{sep}ofc",
        f"{primeiro}{sep}{random.choice(sufixos_naturais)}{sep}{ultimo[0]}" if ultimo else f"{primeiro}{sep}real",
        f"so{sep}{primeiro}",
        f"{primeiro}{sep}{meio}" if meio else f"{primeiro}{sep}real",
        f"{primeiro[0]}{sep}{ultimo}" if ultimo else f"{primeiro}{sep}br",
    ]
    
    return f"{random.choice(padroes)}{numeros}"

def processar_lista_usernames(lista_original):
    resultados = []
    for username_orig in lista_original:
        username_humanizado = humanizar_username(username_orig)
        bio = gerar_bios(None, None, 1)[0]
        resultados.append({
            'username_original': username_orig,
            'username_humanizado': username_humanizado,
            'bio': bio
        })
    return resultados

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs(["📊 Dashboard", "📝 Contas", "👤 Username/Bio", "💬 Comentários", "📤 Exportar", "📥 Importar Lote", "⚙️ Configurações"])

with tab1:
    st.markdown("## 📊 Visão Geral")
    
    stats = get_estatisticas()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card total">
            <span class="material-symbols-outlined" style="font-size: 2rem; color: #00ffff;">group</span>
            <div class="stat-number">{stats['total']}</div>
            <div class="stat-label">Total de Contas</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card pending">
            <span class="material-symbols-outlined" style="font-size: 2rem; color: #f59e0b;">pending</span>
            <div class="stat-number">{stats['pendentes']}</div>
            <div class="stat-label">Pendentes</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card working">
            <span class="material-symbols-outlined" style="font-size: 2rem; color: #3b82f6;">sync</span>
            <div class="stat-number">{stats['em_andamento']}</div>
            <div class="stat-label">Em Andamento</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="stat-card done">
            <span class="material-symbols-outlined" style="font-size: 2rem; color: #8eff71;">check_circle</span>
            <div class="stat-number">{stats['concluidas']}</div>
            <div class="stat-label">Concluídas</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("### 📈 Progresso")
    
    if stats['total'] > 0:
        progresso = (stats['concluidas'] / stats['total']) * 100
        st.progress(progresso / 100)
        st.markdown(f"**{progresso:.1f}%** das contas foram concluídas")
    else:
        st.info("Nenhuma conta cadastrada ainda.")
    
    st.markdown("### 👥 Contas Recentes")
    contas = carregar_contas()
    if contas:
        df = pd.DataFrame(contas[-10:])
        st.dataframe(
            df[['id', 'username_original', 'username_novo', 'status', 'data_cadastro']],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Nenhuma conta cadastrada.")

with tab2:
    st.markdown("## 📝 Gestão de Contas")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### ➕ Adicionar Contas em Massa")
        
        with st.form("adicionar_lote_form"):
            st.markdown("**Formato:** username,senha,proxy (um por linha)")
            texto_lote = st.text_area("Lista de contas", height=200, placeholder="conta1,senha1,proxy1\nconta2,senha2,proxy2\nconta3,,proxy3")
            
            submitted_lote = st.form_submit_button("➕ Importar Contas")
            
            if submitted_lote and texto_lote:
                lista_contas = []
                for linha in texto_lote.strip().split('\n'):
                    if linha.strip():
                        partes = linha.strip().split(',')
                        username_lote = partes[0].strip()
                        senha_lote = partes[1].strip() if len(partes) > 1 else ""
                        proxy_lote = partes[2].strip() if len(partes) > 2 else ""
                        lista_contas.append((username_lote, senha_lote, proxy_lote))
                
                if lista_contas:
                    adicionar_contas_lote(lista_contas)
                    st.success(f"✅ {len(lista_contas)} contas importadas com sucesso!")
                    st.rerun()
    
    with col2:
        st.markdown("### ⚡ Ações Rápidas")
        
        st.markdown("---")
        
        if st.button("🗑️ Limpar Todas", use_container_width=True):
            limpar_todas_contas()
            st.success("Todas as contas foram removidas!")
            st.rerun()
        
        if st.button("📥 Baixar Template", use_container_width=True):
            caminho = gerar_template_excel()
            st.success(f"Template criado: {caminho}")
    
    st.markdown("### 📋 Todas as Contas")
    
    contas = carregar_contas()
    if contas:
        df = pd.DataFrame(contas)
        
        colunas_selecionar = st.multiselect(
            "Selecionar contas",
            options=[c['id'] for c in contas],
            default=[c['id'] for c in contas],
            format_func=lambda x: f"ID {x}: {next((c['username_original'] for c in contas if c['id'] == x), '')}"
        )
        
        if colunas_selecionar:
            st.markdown("#### Editar Contas Selecionadas")
            
            contas_selecionadas = [c for c in contas if c['id'] in colunas_selecionar]
            
            nova_bio = st.selectbox("Gerar nova bio", ["Manter", "Aleatória"] + list(get_categorias().keys()))
            novo_username = st.selectbox("Gerar novo username", ["Manter", "Gerar brasileiro"])
            
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                if st.button("💾 Salvar Alterações", use_container_width=True):
                    for conta in contas_selecionadas:
                        dados = {"status": "em_andamento"}
                        
                        if novo_username == "Gerar brasileiro":
                            dados['username_novo'] = gerar_username_brasileiro()
                        
                        if nova_bio != "Manter":
                            if nova_bio == "Aleatória":
                                dados['bio'] = gerar_bios(None, None, 1)[0]
                            else:
                                dados['bio'] = gerar_bios(nova_bio, None, 1)[0]
                            dados['bio_categoria'] = nova_bio
                        
                        atualizar_conta(conta['id'], dados)
                    
                    st.success("Alterações salvas!")
                    st.rerun()
            
            with col_btn2:
                if st.button("✅ Marcar como Concluída", use_container_width=True):
                    for conta in contas_selecionadas:
                        atualizar_conta(conta['id'], {"status": "concluida"})
                    st.success("Contas marcadas como concluídas!")
                    st.rerun()
            
            for conta in contas_selecionadas:
                with st.expander(f"Conta ID {conta['id']}: {conta['username_original']}"):
                    novo_username_edit = st.text_input(f"Username Novo (ID {conta['id']})", conta.get('username_novo', ''), key=f"user_{conta['id']}")
                    nova_bio_edit = st.text_area(f"Bio (ID {conta['id']})", conta.get('bio', ''), key=f"bio_{conta['id']}")
                    foto_path_edit = st.text_input(f"Foto Path (ID {conta['id']})", conta.get('foto_path', ''), key=f"foto_{conta['id']}")
                    status_edit = st.selectbox(f"Status (ID {conta['id']})", ["pendente", "em_andamento", "concluida"], 
                                            index=["pendente", "em_andamento", "concluida"].index(conta.get('status', 'pendente')), 
                                            key=f"status_{conta['id']}")
                    
                    if st.button(f"💾 Salvar ID {conta['id']}", key=f"save_{conta['id']}"):
                        atualizar_conta(conta['id'], {
                            'username_novo': novo_username_edit,
                            'bio': nova_bio_edit,
                            'foto_path': foto_path_edit,
                            'status': status_edit
                        })
                        st.success(f"Conta {conta['id']} atualizada!")
                        st.rerun()
    else:
        st.info("Nenhuma conta cadastrada. Adicione contas na seção acima.")

with tab3:
    st.markdown("## 👤 Gerador de Username & Bio")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 👤 Gerar Username")
        
        st.markdown("#### Gerar Username Aleatório")
        if st.button("🎲 Gerar Username Brasileiro"):
            username = gerar_username_brasileiro()
            st.code(username)
        
        st.markdown("#### Gerar Lista de Usernames")
        qtd_usernames = st.number_input("Quantidade", min_value=1, max_value=100, value=10)
        
        if st.button(f"🎲 Gerar {qtd_usernames} Usernames"):
            usernames = gerar_lista_usernames(qtd_usernames)
            for u in usernames:
                st.code(u)
    
    with col2:
        st.markdown("### 📝 Gerar Bio (estilo bio raiz)")
        st.caption("Preencha os campos para gerar bios personalizadas")
        
        with st.form("form_bio_prompt"):
            paixao = st.text_input(
                "Paixão Principal",
                placeholder="Ex: 100% Corinthians, Grato a Deus, Apaixonado por Fusca"
            )
            hobbies = st.text_input(
                "Hobbies / O que ama fazer",
                placeholder="Ex: Churrasco, Games, Viajar, Academia"
            )
            frase = st.text_input(
                "Frase de Impacto ou Estilo de Vida",
                placeholder="Ex: Onde estiver, estarei / Vivendo do meu jeito"
            )
            vibe = st.selectbox(
                "Vibe do Perfil",
                get_vibes()
            )
            cidade = st.text_input(
                "Cidade / Origem (opcional)",
                placeholder="Ex: 011, Cria de BH, Interior de SP"
            )
            
            gerar_bio_btn = st.form_submit_button("✨ Gerar Bios", use_container_width=True)
        
        if gerar_bio_btn:
            bios_geradas = gerar_bio_prompt(
                paixao=paixao,
                hobbies=hobbies,
                frase=frase,
                vibe=vibe,
                cidade=cidade
            )
            st.session_state['bios_prompt'] = bios_geradas
        
        if 'bios_prompt' in st.session_state and st.session_state['bios_prompt']:
            st.markdown("### 👀 Bios Geradas")
            bios_lista = st.session_state['bios_prompt']
            
            texto_copiar = '\n'.join(bios_lista)
            st.code(texto_copiar, language=None)
            
            st.download_button(
                label="📥 Baixar .txt",
                data=texto_copiar,
                file_name="bios_geradas.txt",
                mime="text/plain",
                use_container_width=True
            )
            
            if st.button("🗑️ Limpar Bios"):
                del st.session_state['bios_prompt']
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 📝 Gerar Bios por Categoria")
        
        cats = get_categorias()
        categoria_bio = st.selectbox("Categoria", ["Aleatória"] + list(cats.keys()))
        
        subcat = None
        if categoria_bio != "Aleatória":
            subcats = cats.get(categoria_bio)
            if subcats:
                subcat = st.selectbox("Time", ["Todos"] + subcats)
                if subcat == "Todos":
                    subcat = None
        
        qtd_cat = st.number_input("Quantidade", min_value=1, max_value=50, value=5, key="qtd_cat")
        
        if st.button("🎲 Gerar Bios"):
            bios_cat = gerar_bios(
                None if categoria_bio == "Aleatória" else categoria_bio,
                subcat,
                int(qtd_cat)
            )
            st.session_state['bios_categoria'] = bios_cat
        
        if 'bios_categoria' in st.session_state and st.session_state['bios_categoria']:
            bios_lista = st.session_state['bios_categoria']
            
            texto_copiar = '\n'.join(bios_lista)
            st.code(texto_copiar, language=None)
            
            st.download_button(
                label="📥 Baixar .txt",
                data=texto_copiar,
                file_name="bios_categoria.txt",
                mime="text/plain",
                use_container_width=True
            )
            
            if st.button("🗑️ Limpar"):
                del st.session_state['bios_categoria']
                st.rerun()
        
        st.markdown("### 👥 Gerar Nome Completo")
        
        if st.button("👤 Gerar Nome Brasileiro"):
            nome = gerar_nome_completo()
            st.code(nome)

with tab4:
    st.markdown("## 💬 Gerador de Comentários")
    
    st.markdown("### 📝 Inserir Comentários Base")
    
    comentarios_input = st.text_area("Digite seus comentários base (um por linha):", 
                                     height=150, 
                                     placeholder="Comentário 1\nComentário 2\nComentário 3\n...")
    
    st.markdown("### ⚙️ Configurações")
    
    col_qtd, col_tipo = st.columns(2)
    
    with col_qtd:
        quantidade_comentarios = st.number_input("Quantos comentários gerar?", 
                                                 min_value=1, max_value=500, value=10)
    
    with col_tipo:
        usar_templates = st.checkbox("Usar templates prontos", value=False)
    
    if usar_templates:
        templates = get_templates_comentarios()
        st.markdown("#### Templates Disponíveis")
        template_opcoes = {'elogio': '👍 Elogio', 'curtida': '❤️ Curtida', 
                          'motivacional': '💪 Motivacional', 'curioso': '❓ Curioso', 
                          'engajamento': '🔗 Engajamento'}
        template_escolhido = st.selectbox("Escolher template:", 
                                           list(templates.keys()),
                                           format_func=lambda x: template_opcoes.get(x, x))
        comentarios_base = templates[template_escolhido]
        st.markdown(f"**{len(comentarios_base)}** comentários base carregados")
    else:
        comentarios_base = [c.strip() for c in comentarios_input.split('\n') if c.strip()]
    
    if st.button("🔄 Gerar Comentários"):
        if comentarios_base:
            comentarios_gerados = gerar_comentarios_lista(comentarios_base, quantidade_comentarios)
            st.session_state['comentarios_gerados'] = comentarios_gerados
        else:
            st.warning("Adicione comentários base ou selecione um template!")
    
    if 'comentarios_gerados' in st.session_state and st.session_state['comentarios_gerados']:
        comentarios = st.session_state['comentarios_gerados']
        
        st.markdown("### 👀 Comentários Gerados")
        st.markdown(f"**{len(comentarios)}** comentários únicos")
        
        for i, c in enumerate(comentarios):
            st.markdown(f"`{i+1}.` {c}")
        
        col_exp, col_cpy, col_lim = st.columns(3)
        
        with col_exp:
            if st.button("📥 Exportar .txt"):
                caminho = f"master_minds/data/comentarios_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.txt"
                with open(caminho, 'w', encoding='utf-8') as f:
                    for c in comentarios:
                        f.write(c + '\n')
                st.success(f"Salvo em: {caminho}")
                
                with open(caminho, 'r', encoding='utf-8') as f:
                    st.download_button(
                        label="⬇️ Baixar arquivo",
                        data=f.read(),
                        file_name=f"comentarios_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
        
        with col_cpy:
            if st.button("📋 Copiar Todos"):
                texto = '\n'.join(comentarios)
                st.code(texto)
                st.success("Copie o código acima!")
        
        with col_lim:
            if st.button("🗑️ Limpar"):
                del st.session_state['comentarios_gerados']
                st.rerun()

with tab5:
    st.markdown("## 📤 Exportar para Excel")
    
    contas = carregar_contas()
    
    if not contas:
        st.warning("Nenhuma conta para exportar.")
    else:
        st.markdown("### Selecionar Colunas para Exportar")
        
        todas_colunas = ['id', 'username_original', 'senha', 'proxy', 'username_novo', 'nome_completo', 'bio', 'bio_categoria', 'foto_path', 'status', 'data_cadastro', 'data_alteracao']
        
        colunas_selecionadas = st.multiselect(
            "Colunas",
            todas_colunas,
            default=['username_original', 'username_novo', 'bio', 'status']
        )
        
        st.markdown("### Filtrar por Status")
        filtro_status = st.multiselect("Status", ["pendente", "em_andamento", "concluida"], default=["pendente", "em_andamento", "concluida"])
        
        contas_filtradas = [c for c in contas if c['status'] in filtro_status]
        
        st.markdown(f"**{len(contas_filtradas)}** contas selecionadas para exportação")
        
        if st.button("📤 Exportar para Excel"):
            caminho = exportar_para_excel(contas_filtradas, colunas_selecionadas=colunas_selecionadas)
            st.success(f"✅ Exportado com sucesso para: {caminho}")
            
            with open(caminho, "rb") as f:
                st.download_button(
                    label="📥 Baixar Arquivo Excel",
                    data=f,
                    file_name=f"contas_export_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        if contas_filtradas:
            st.markdown("### Preview")
            df_preview = pd.DataFrame(contas_filtradas)
            colunas_preview = [c for c in colunas_selecionadas if c in df_preview.columns]
            st.dataframe(df_preview[colunas_preview], use_container_width=True)

with tab6:
    st.markdown("## 📥 Importar Lote")
    
    st.markdown("### 📁 Carregar Arquivo")
    
    uploaded_file = st.file_uploader("Escolher arquivo (.txt ou .csv)", type=['txt', 'csv'])
    
    if uploaded_file is not None:
        content = uploaded_file.getvalue().decode('utf-8')
        linhas = [l.strip() for l in content.split('\n') if l.strip()]
        
        st.success(f"📄 {len(linhas)} usernames carregados!")
        
        if st.button("🔄 Humanizar & Gerar Bios"):
            resultados = processar_lista_usernames(linhas)
            st.session_state['resultados_importacao'] = resultados
            st.rerun()
    
    if 'resultados_importacao' in st.session_state and st.session_state['resultados_importacao']:
        resultados = st.session_state['resultados_importacao']
        
        st.markdown("### 👀 Preview - Verificar antes de importar")
        
        df_preview = pd.DataFrame(resultados)
        
        st.dataframe(df_preview, use_container_width=True)
        
        st.markdown(f"**{len(resultados)}** contas processadas")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("✅ Confirmar & Importar", use_container_width=True):
                lista_contas = [(r['username_original'], '', '') for r in resultados]
                adicionar_contas_lote(lista_contas)
                
                contas = carregar_contas()
                for i, r in enumerate(resultados):
                    if i < len(contas):
                        atualizar_conta(contas[-len(resultados)+i]['id'], {
                            'username_novo': r['username_humanizado'],
                            'bio': r['bio'],
                            'status': 'em_andamento'
                        })
                
                del st.session_state['resultados_importacao']
                st.success(f"✅ {len(resultados)} contas importadas com sucesso!")
                st.rerun()
        
        with col_btn2:
            if st.button("📤 Exportar Excel", use_container_width=True):
                caminho = f"master_minds/data/lote_humanizado_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                df_export = pd.DataFrame(resultados)
                df_export.to_excel(caminho, index=False, engine='openpyxl')
                
                with open(caminho, "rb") as f:
                    st.download_button(
                        label="📥 Baixar Excel",
                        data=f,
                        file_name=f"contas_humanizadas_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            
            if st.button("🗑️ Descartar", use_container_width=True):
                del st.session_state['resultados_importacao']
                st.rerun()
    
    st.markdown("---")
    st.markdown("### 💡 Exemplo de Formato")
    st.markdown("""
    O arquivo deve conter um username por linha:
    ```
    maria_silva_ribeiro960
    juliana_souza_ribeiro138
    camila_souza_souza337
    ```
    
    O sistema irá:
    1. Remover os números
    2. Manter nome_sobrenome
    3. Gerar bio brasileira aleatória
    """)

with tab7:
    st.markdown("## ⚙️ Configurações")
    
    st.markdown("### 📁 Estrutura de Pastas")
    
    estrutura = {
        "master_minds/": "Pasta principal",
        "  ├── app.py": "Dashboard principal",
        "  ├── generators/": "Módulos geradores",
        "  │   ├── nome.py": "Gerador de nomes",
        "  │   ├── bio.py": "Gerador de bios",
        "  │   └── username.py": "Gerador de usernames brasileiros",
        "  ├── utils/": "Utilitários",
        "  │   ├── contas.py": "Gestão de contas",
        "  │   └── excel_export.py": "Exportação Excel",
        "  └── data/": "Dados locais",
        "assets/": "Recursos (fotos)",
        "  └── fotos/": "Fotos geradas",
    }
    
    for path, desc in estrutura.items():
        st.markdown(f"**{path}** - {desc}")
    
    st.markdown("### 🚀 Como Rodar")
    st.code("pip install -r requirements.txt\nstreamlit run master_minds/app.py", language="bash")
    
    st.markdown("### 📦 Instalar ComfyUI")
    st.info("Para integrar geração de fotos, você precisará instalar o ComfyUI localmente.")
    
    if st.button("📥 Ver Guia de Instalação ComfyUI"):
        st.markdown("""
        ### Guia de Instalação do ComfyUI
        
        1. **Clone o repositório do ComfyUI:**
        ```bash
        git clone https://github.com/comfyanonymous/ComfyUI
        ```
        
        2. **Instale as dependências:**
        ```bash
        cd ComfyUI
        pip install -r requirements.txt
        ```
        
        3. **Execute o ComfyUI:**
        ```bash
        python main.py
        ```
        
        4. **Acesse no navegador:**
        ```
        http://127.0.0.1:8188
        ```
        
        O ComfyUI será usado para gerar fotos humanizadas para os perfis.
        """)

st.markdown("---")
st.markdown('<div style="text-align: center; color: #666;">MASTER MINDS v1.0 | Sistema de Organização de Contas</div>', unsafe_allow_html=True)
