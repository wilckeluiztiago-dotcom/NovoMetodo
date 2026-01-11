"""
Módulo de Estatística Descritiva Robusta.
Focado em distribuições de cauda pesada onde média/variância falham.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from scipy.stats import iqr

class EstatisticaDescritiva:
    
    @staticmethod
    def resumo(dados):
        """
        Retorna um dicionário com métricas robustas.
        """
        dados = np.array(dados)
        return {
            "Mediana": np.median(dados),
            "IQR": iqr(dados),
            "Kurtosis_Wilcke": EstatisticaDescritiva.curtose_bicaudal(dados),
            "Assimetria_Quantil": EstatisticaDescritiva.skew_quantil(dados)
        }
        
    @staticmethod
    def curtose_bicaudal(dados):
        """
        Uma medida de pesadez das caudas baseada em decis (10% vs 90%).
        """
        q95 = np.percentile(dados, 95)
        q05 = np.percentile(dados, 5)
        q75 = np.percentile(dados, 75)
        q25 = np.percentile(dados, 25)
        
        return (q95 - q05) / (q75 - q25) if (q75 - q25) > 0 else 0

    @staticmethod
    def skew_quantil(dados):
        """
        Bowley Skewness (baseada em quartis).
        """
        q75 = np.percentile(dados, 75)
        q25 = np.percentile(dados, 25)
        q50 = np.percentile(dados, 50)
        
        if (q75 - q25) == 0: return 0
        return (q75 + q25 - 2*q50) / (q75 - q25)
