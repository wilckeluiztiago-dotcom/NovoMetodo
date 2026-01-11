"""
Módulo Medidor de Caos.
Calcula dimensões fractais e expoentes de Lyapunov.
Autor: Luiz Tiago Wilcke
"""

import numpy as np

class MedidorCaos:
    """
    Avalia a complexidade dinâmica de um sistema.
    """
    
    @staticmethod
    def dimensao_correlacao(serie, m=2, r_vals=None):
        """
        Estima a Dimensão de Correlação (D2) pelo algoritmo de Grassberger-Procaccia simplificado.
        """
        if r_vals is None:
            r_vals = np.logspace(-2, 0, 10) * (np.max(serie) - np.min(serie))
            
        n = len(serie)
        C_r = []
        
        # Incorporação manual em m dimensões (embedding) seria pesado, 
        # aqui usamos uma heurística rápida baseada em diferenças
        
        for r in r_vals:
            # Contar pares com distância < r
            # Simpson's trick for O(N) rough estimate or full O(N^2)
            # Vamos fazer uma estimativa estatística rápida
            diffs = np.abs(np.subtract.outer(serie[:100], serie[:100])) # Amostra para velocidade
            count = np.sum(diffs < r)
            C_r.append(count / (100**2))
            
        # Log-Log plot slope
        log_r = np.log(r_vals)
        log_Cr = np.log(np.array(C_r) + 1e-10)
        
        slope, _ = np.polyfit(log_r, log_Cr, 1)
        return slope

    @staticmethod
    def expoente_lyapunov(serie):
        """
        Estima o maior expoente de Lyapunov (lambda_1).
        > 0 : Caos
        < 0 : Estável
        """
        # Método de Rosenstein simplificado para séries 1D
        d = np.log(np.abs(np.diff(serie)))
        # Média da divergência ao longo do tempo
        return np.mean(d) if len(d) > 0 else 0.0
