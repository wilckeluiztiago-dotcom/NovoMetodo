"""
Módulo Gerador de Relatórios.
Compila os achados em um arquivo Markdown legível.
Autor: Luiz Tiago Wilcke
"""

import datetime

class RelatorioWilcke:
    
    def __init__(self, titulo="Relatório de Análise Wilcke"):
        self.titulo = titulo
        self.conteudo = []
        self.adicionar_cabecalho()
        
    def adicionar_cabecalho(self):
        self.conteudo.append(f"# {self.titulo}")
        self.conteudo.append(f"**Data:** {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}")
        self.conteudo.append(f"**Autor:** Luiz Tiago Wilcke")
        self.conteudo.append(f"**Método:** Método Estatístico Wilcke (MEW) v1.0")
        self.conteudo.append("---\n")
        
    def adicionar_secao(self, titulo, texto):
        self.conteudo.append(f"## {titulo}")
        self.conteudo.append(texto + "\n")
        
    def adicionar_imagem(self, caminho_imagem, legenda):
        self.conteudo.append(f"![{legenda}]({caminho_imagem})")
        self.conteudo.append(f"*{legenda}*\n")
        
    def salvar(self, caminho_arquivo="relatorio_final.md"):
        with open(caminho_arquivo, 'w', encoding='utf-8') as f:
            f.write("\n".join(self.conteudo))
