"""
Módulo de Gerenciamento de Dados (I/O).
Autor: Luiz Tiago Wilcke
"""

import pandas as pd
import numpy as np
import os

class IOManager:
    
    @staticmethod
    def carregar_csv(caminho):
        """
        Carrega dados de CSV e trata NaNs.
        """
        if not os.path.exists(caminho):
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
        return pd.read_csv(caminho).fillna(method='ffill')
        
    @staticmethod
    def salvar_resultados(dados, nome_arquivo):
        """
        Salva resultados em CSV ou JSON.
        """
        if isinstance(dados, pd.DataFrame):
            dados.to_csv(nome_arquivo, index=False)
        elif isinstance(dados, dict):
            import json
            with open(nome_arquivo, 'w') as f:
                json.dump(dados, f, indent=4)
        else:
            np.savetxt(nome_arquivo, dados)
            
    @staticmethod
    def exportar_latex_tabela(dataframe):
        """
        Gera código LaTeX para tabelas de relatórios.
        """
        return dataframe.to_latex(index=False)
