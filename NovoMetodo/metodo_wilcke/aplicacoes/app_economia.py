"""
Aplicação de Economia e Mercado Financeiro (Bolsa).
Utiliza o Método Wilcke para prever riscos de cauda e reversões.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from ..core.distribuicao_wilcke import DistribuicaoWilcke
from ..core.motor_estocastico import MotorEstocastico
from ..analise.analise_sinal import AnalisadorSinal

class AnaliseBolsaWilcke:
    
    def __init__(self):
        self.motor = MotorEstocastico(hurst=0.65) # Persistente
        self.analisador = AnalisadorSinal()
        
    def simular_cenario_crash(self, preco_atual, dias=252):
        """
        Simula um caminho de preço considerando cisnes negros (Fat Tails).
        """
        # Caminhada com volatilidade estocástica
        retornos = self.motor.gerar_ruido_fractal(dias) * 0.02
        
        # Injetar Evento Extremo Wilcke
        # A probabilidade de um crash de 10 sigmas é muito maior no nosso modelo
        dist = DistribuicaoWilcke(alpha=1.2, beta=0.8) # Cauda muito pesada
        choque_exogeno = dist.gerar_amostra(dias)
        
        # Se choque > limiar, aplica queda
        mascara_crash = choque_exogeno > 10.0
        retornos[mascara_crash] -= (choque_exogeno[mascara_crash] * 0.01)
        
        precos = [preco_atual]
        for r in retornos:
            precos.append(precos[-1] * (1 + r))
            
        return np.array(precos)
        
    def calcular_risco_wilcke(self, serie_precos):
        """
        Calcula o 'Value at Risk' (VaR) modificado pela métrica de Wilcke.
        """
        retornos = np.diff(np.log(serie_precos))
        # Energia de Wilcke para detectar volatilidade oculta
        energia = self.analisador.transformada_wilcke(retornos)
        
        # O risco é proporcional à energia acumulada recente
        risco_imediato = np.mean(energia[-10:])
        return risco_imediato
