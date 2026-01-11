"""
Módulo de Álgebra Espacial e Kernels.
Focado em problemas de geometria estocástica (Formigueiros, Partículas).
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from .constantes import W_CONSTANTE

class KernelEspacial:
    """
    Define funções de interação espacial baseadas na métrica de Wilcke.
    Utilizado para calcular intensidade de campos ou probabilidade de presença.
    """
    
    @staticmethod
    def distancia_wilcke(p1, p2):
        """
        Calcula a distância não-euclidiana modificada pela curvatura local do método.
        p1, p2: Arrays numpy coordenadas (x, y) ou (x, y, z)
        """
        diff = np.array(p1) - np.array(p2)
        dist_euclid = np.linalg.norm(diff)
        
        # A métrica de Wilcke contrai o espaço em longas distâncias (efeito de tunelamento estatístico)
        # d_w = d * (1 - e^(-d/W))
        return dist_euclid * (1 - np.exp(-dist_euclid / W_CONSTANTE))

    @staticmethod
    def kernel_interacao(distancia, raio_influencia=1.0):
        """
        Função de Kernel K(d).
        Decai suavemente mas possui um 'plateau' central de estabilidade.
        """
        # Kernel Quártico Modificado
        u = distancia / raio_influencia
        if u > 1:
            return 0.0
        
        # (1 - u^2)^W
        return (1 - u**2) ** W_CONSTANTE

    @staticmethod
    def densidade_local(pontos, ponto_consulta, raio):
        """
        Calcula a densidade estimada em um ponto baseada em vizinhos.
        """
        densidade = 0.0
        for p in pontos:
            d = KernelEspacial.distancia_wilcke(p, ponto_consulta)
            densidade += KernelEspacial.kernel_interacao(d, raio)
        return densidade
