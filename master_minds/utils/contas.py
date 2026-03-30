import json
import os
from datetime import datetime

DATA_FILE = "master_minds/data/contas.json"

def carregar_contas():
    if not os.path.exists(DATA_FILE):
        return []
    
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def salvar_contas(contas):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(contas, f, ensure_ascii=False, indent=2)

def adicionar_conta(username, senha=None, proxy=None):
    contas = carregar_contas()
    
    novo_id = max((c['id'] for c in contas), default=0) + 1

    nova_conta = {
        "id": novo_id,
        "username_original": username,
        "senha": senha,
        "proxy": proxy,
        "username_novo": "",
        "nome_completo": "",
        "bio": "",
        "bio_categoria": "",
        "foto_path": "",
        "status": "pendente",
        "data_cadastro": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "data_alteracao": ""
    }
    
    contas.append(nova_conta)
    salvar_contas(contas)
    return nova_conta

def adicionar_contas_lote(lista_contas):
    contas_atuais = carregar_contas()
    novo_id = max((c['id'] for c in contas_atuais), default=0) + 1
    
    novas = []
    for username, senha, proxy in lista_contas:
        conta = {
            "id": novo_id,
            "username_original": username,
            "senha": senha,
            "proxy": proxy,
            "username_novo": "",
            "nome_completo": "",
            "bio": "",
            "bio_categoria": "",
            "foto_path": "",
            "status": "pendente",
            "data_cadastro": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "data_alteracao": ""
        }
        novas.append(conta)
        novo_id += 1
    
    contas_atuais.extend(novas)
    salvar_contas(contas_atuais)
    return novas

def atualizar_conta(conta_id, dados):
    contas = carregar_contas()
    
    for i, conta in enumerate(contas):
        if conta['id'] == conta_id:
            contas[i].update(dados)
            contas[i]['data_alteracao'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            break
    
    salvar_contas(contas)

def excluir_conta(conta_id):
    contas = carregar_contas()
    contas = [c for c in contas if c['id'] != conta_id]
    
    for i, conta in enumerate(contas):
        conta['id'] = i + 1
    
    salvar_contas(contas)

def get_conta(conta_id):
    contas = carregar_contas()
    for conta in contas:
        if conta['id'] == conta_id:
            return conta
    return None

def get_estatisticas():
    contas = carregar_contas()
    
    total = len(contas)
    pendentes = len([c for c in contas if c['status'] == 'pendente'])
    em_andamento = len([c for c in contas if c['status'] == 'em_andamento'])
    concluidas = len([c for c in contas if c['status'] == 'concluida'])
    
    return {
        'total': total,
        'pendentes': pendentes,
        'em_andamento': em_andamento,
        'concluidas': concluidas
    }

def get_contas_por_status(status):
    contas = carregar_contas()
    return [c for c in contas if c['status'] == status]

def limpar_todas_contas():
    salvar_contas([])
