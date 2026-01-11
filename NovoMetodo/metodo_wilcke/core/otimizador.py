"""
Módulo Otimizador de Parâmetros.
Ajusta as constantes alpha e beta e hurst aos dados observados.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from scipy.optimize import minimize
from .distribuicao_wilcke import DistribuicaoWilcke

class OtimizadorWilcke:
    """
    Classe responsável por encontrar os melhores parâmetros do Modelo Wilcke
    para um conjunto de dados (ex: retorno de ações, energias de partículas).
    """
    
    def __init__(self, dados):
        self.dados = np.abs(np.array(dados)) # Trabalhamos com magnitude absoluta por padrão na PDF
        self.dados = self.dados[self.dados > 0] # Evitar zeros para logs
        
    def _log_likelihood(self, params):
        """
        Calcula o Log-Likelihood negativo para minimização.
        params: [alpha, beta]
        """
        alpha, beta = params
        if alpha <= 0 or beta <= 0:
            return 1e10 # Penalidade enorme
            
        dist = DistribuicaoWilcke(alpha, beta)
        pdf_vals = dist.pdf(self.dados)
        
        # Evitar log(0)
        pdf_vals = np.maximum(pdf_vals, 1e-10)
        
        return -np.sum(np.log(pdf_vals))
        
    def ajustar(self):
        """
        Executa o ajuste de máxima verossimilhança.
        Retorna: (alpha_otimo, beta_otimo)
        """
        # Chute inicial
        chute = [1.5, 1.0]
        
        res = minimize(self._log_likelihood, chute, method='Nelder-Mead', tol=1e-4)
        
        if res.success:
            return res.x # [alpha, beta]
        else:
            print("Aviso: Otimização não convergiu perfeitamente.")
            return res.x
