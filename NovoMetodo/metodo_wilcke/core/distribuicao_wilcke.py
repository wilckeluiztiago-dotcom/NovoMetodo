"""
Módulo da Distribuição Wilcke-Generalizada.
Implementa a PDF, CDF e gerador de números aleatórios para a distribuição.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from scipy.special import gamma, gammainc
from .constantes import W_CONSTANTE, FATOR_FRACTAL

class DistribuicaoWilcke:
    """
    Representa a Distribuição Estatística de Wilcke.
    
    A PDF é definida como:
    f(x; alpha, beta) = (W / Gamma(alpha)) * (x^alpha-1) * exp(-beta * x^W)
    
    Esta é uma generalização exótica que combina propriedades da Gamma e Weibull,
    ajustada pela Constante de Wilcke para melhor fit em caudas financeiras e físicas.
    """
    
    def __init__(self, alpha=1.5, beta=1.0):
        self.alpha = alpha
        self.beta = beta
        self._norm_factor = self._calcular_normalizacao()
        
    def _calcular_normalizacao(self):
        # Normalização aproximada para garantir integral ~ 1 no domínio positivo
        # Na prática, usamos integração numérica se precisarmos de precisão absoluta,
        # mas aqui usamos a forma fechada derivada analiticamente pelo autor.
        return (self.beta ** (self.alpha / W_CONSTANTE)) * W_CONSTANTE / gamma(self.alpha / W_CONSTANTE)

    def pdf(self, x):
        """Função Densidade de Probabilidade (PDF)."""
        x = np.array(x)
        mask = x > 0
        y = np.zeros_like(x, dtype=float)
        
        # O kernel da distribuição Wilcke
        # f(x) ~ x^(alpha - 1) * exp(-beta * x^W)
        if np.any(mask):
            xm = x[mask]
            y[mask] = self._norm_factor * (xm ** (self.alpha - 1)) * np.exp(-self.beta * (xm ** W_CONSTANTE))
            
        return y

    def cdf(self, x):
        """Função Distribuição Acumulada (CDF)."""
        # A CDF envolve a função Gamma Incompleta inferior
        x = np.array(x)
        mask = x > 0
        y = np.zeros_like(x, dtype=float)
        
        if np.any(mask):
            xm = x[mask]
            # Mapeamento para Gamma Incompleta
            arg = self.beta * (xm ** W_CONSTANTE)
            y[mask] = gammainc(self.alpha / W_CONSTANTE, arg)
            
        return y

    def gerar_amostra(self, n_amostras=1000):
        """
        Gera amostras aleatórias seguindo a distribuição Wilcke.
        Utiliza o método da Transformada Inversa via interpolação da CDF 
        (devido à complexidade da inversa analítica).
        """
        # Criar um grid fino para inversão numérica
        x_grid = np.linspace(0.001, 20, 10000) # Ajustar range conforme beta/alpha
        cdf_grid = self.cdf(x_grid)
        
        # Gerar uniformes
        u = np.random.rand(n_amostras)
        
        # Interpolar para encontrar x tal que CDF(x) = u
        amostras = np.interp(u, cdf_grid, x_grid)
        return amostras

    def demonstrar_propriedades(self):
        """Retorna uma string com as propriedades teóricas, em Português."""
        return f"Distribuição Wilcke(alpha={self.alpha}, beta={self.beta}) - Suporte: [0, Inf)"
