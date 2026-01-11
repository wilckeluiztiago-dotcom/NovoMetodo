"""
Aplicação de Biologia Espacial (Formigueiros).
Modelagem de competição territorial e distribuição de colônias.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from ..core.kernel_espacial import KernelEspacial
from ..core.distribuicao_wilcke import DistribuicaoWilcke

class ModeloFormigueiros:
    
    def __init__(self, largura_terreno=1000, altura_terreno=1000):
        self.largura = largura_terreno
        self.altura = altura_terreno
        self.colonias = [] # Lista de (x, y)
        
    def semear_colonias(self, n_colonias=50):
        """
        Distribui colônias aleatoriamente, mas algumas sobrevivem baseadas na competição.
        """
        # Posições iniciais aleatórias
        candidatos_x = np.random.uniform(0, self.largura, n_colonias * 2)
        candidatos_y = np.random.uniform(0, self.altura, n_colonias * 2)
        candidatos = np.column_stack((candidatos_x, candidatos_y))
        
        aprovados = []
        
        # Processo de inibição sequencial de Wilcke
        # Colônias grandes inibem novas próximas
        dist_tamanho = DistribuicaoWilcke(alpha=2.0, beta=1.5)
        tamanhos = dist_tamanho.gerar_amostra(len(candidatos))
        
        for i, ponto in enumerate(candidatos):
            raio_territorio = tamanhos[i] * 10
            
            conflito = False
            for (p_aprov, r_aprov) in aprovados:
                # Distância Wilcke considera topologia do terreno (aqui plana, mas o kernel é não-linear)
                d = KernelEspacial.distancia_wilcke(ponto, p_aprov)
                if d < (raio_territorio + r_aprov):
                    conflito = True
                    break
            
            if not conflito:
                aprovados.append((ponto, raio_territorio))
                if len(aprovados) >= n_colonias:
                    break
                    
        self.colonias = [p for p, r in aprovados]
        return self.colonias

    def analisar_padrao_espacial(self):
        """
        Analisa se a distribuição é aleatória, agrupada ou regular.
        Usa Vizinho Mais Próximo (Nearest Neighbor Analysis).
        """
        if len(self.colonias) < 2:
            return "Dados insuficientes"
            
        distancias_minimas = []
        for i, p1 in enumerate(self.colonias):
            dists = []
            for j, p2 in enumerate(self.colonias):
                if i != j:
                    dists.append(np.linalg.norm(np.array(p1) - np.array(p2)))
            if dists:
                distancias_minimas.append(min(dists))
                
        media_obs = np.mean(distancias_minimas)
        densidade = len(self.colonias) / (self.largura * self.altura)
        media_esp = 0.5 / np.sqrt(densidade)
        
        indice_R = media_obs / media_esp
        
        if indice_R < 1:
            return f"Agrupado (Cluster) - R={indice_R:.2f}"
        elif indice_R > 1:
            return f"Regular (Competição Uniforme) - R={indice_R:.2f}"
        else:
            return "Aleatório"
