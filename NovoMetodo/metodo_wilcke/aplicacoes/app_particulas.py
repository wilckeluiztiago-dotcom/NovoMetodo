"""
Aplicação de Física de Partículas.
Classificação de trajetórias e detecção de anomalias no colisor.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from ..core.kernel_espacial import KernelEspacial
from ..core.constantes import W_CONSTANTE

class ClassificadorParticulas:
    
    def __init__(self):
        pass
        
    def analisar_trajetoria(self, pontos_trajetoria):
        """
        Analisa a curvatura de Wilcke de uma trajetória para identificar a partícula.
        pontos_trajetoria: Array (N, 3)
        """
        pontos = np.array(pontos_trajetoria)
        curvatura_acumulada = 0.0
        
        for i in range(len(pontos) - 2):
            p1 = pontos[i]
            p2 = pontos[i+1]
            p3 = pontos[i+2]
            
            # Cálculo simplificado de curvatura em espaço discreto usando métrica Wilcke
            d12 = KernelEspacial.distancia_wilcke(p1, p2)
            d23 = KernelEspacial.distancia_wilcke(p2, p3)
            d13 = KernelEspacial.distancia_wilcke(p1, p3)
            
            # Se for uma reta, d12 + d23 ~ d13. Se curvo, maior.
            # Desvio da geodésica
            desvio = (d12 + d23) - d13
            curvatura_acumulada += desvio
            
        return curvatura_acumulada
    
    def identificar_particula(self, curvatura):
        """
        Classifica baseada na assinatura de curvatura.
        """
        if curvatura < 0.1 * W_CONSTANTE:
            return "Neutrino ou Fóton (Baixa Interação)"
        elif curvatura < 5.0 * W_CONSTANTE:
            return "Elétron / Múon"
        else:
            return "Hádron Pesado / Jato"
