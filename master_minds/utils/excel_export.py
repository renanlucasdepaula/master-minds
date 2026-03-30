import pandas as pd
import os
from datetime import datetime

def exportar_para_excel(contas, caminho=None, colunas_selecionadas=None):
    if not contas:
        return None
    
    if colunas_selecionadas is None:
        colunas_selecionadas = ['username_original', 'username_novo', 'bio', 'nome_completo', 'foto_path', 'status']
    
    df = pd.DataFrame(contas)
    
    colunas_validas = [c for c in colunas_selecionadas if c in df.columns]
    df = df[colunas_validas]
    
    if caminho is None:
        data_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        caminho = f"master_minds/data/export_contas_{data_str}.xlsx"
    
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    
    df.to_excel(caminho, index=False, engine='openpyxl')
    
    return caminho

def exportar_contas_selecionadas(contas_selecionadas, colunas=None):
    if not contas_selecionadas:
        return None
    
    ids = [c['id'] for c in contas_selecionadas]
    
    return exportar_para_excel(contas_selecionadas, colunas_selecionadas=colunas)

def importar_de_excel(caminho):
    df = pd.read_excel(caminho, engine='openpyxl')
    return df.to_dict('records')

def gerar_template_excel():
    colunas = ['username_original', 'senha', 'proxy', 'username_novo', 'nome_completo', 'bio', 'bio_categoria', 'foto_path', 'status']
    
    df = pd.DataFrame(columns=colunas)
    
    data_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    caminho = f"master_minds/data/template_importacao_{data_str}.xlsx"
    
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    df.to_excel(caminho, index=False, engine='openpyxl')
    
    return caminho
