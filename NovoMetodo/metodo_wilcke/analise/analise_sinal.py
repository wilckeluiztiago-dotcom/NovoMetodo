"""
Módulo de Análise de Sinal.
Implementa a Transformada de Wilcke e filtragem adaptativa.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from scipy.signal import hilbert

class AnalisadorSinal:
    """
    Ferramentas para decomposição e análise de séries temporais.
    """
    
    @staticmethod
    def transformada_wilcke(sinal):
        """
        A Transformada de Wilcke combina a Transformada de Hilbert com 
        uma ponderação de entropia local para destacar eventos extremos.
        """
        sinal_analitico = hilbert(sinal)
        envelope = np.abs(sinal_analitico)
        fase = np.angle(sinal_analitico)
        
        # Derivada da fase = Frequência Instantânea
        freq_inst = np.diff(np.unwrap(fase))
        freq_inst = np.append(freq_inst, freq_inst[-1]) # Padding
        
        # Energia de Wilcke: Energia * (1 + |FreqInst|)
        energia_wilcke = (envelope ** 2) * (1 + np.abs(freq_inst))
        
        return energia_wilcke

    @staticmethod
    def filtrar_evento_extremo(sinal, limiar_sigma=3.0):
        """
        Identifica pontos onde o método falha ou detecta anomalias de "Cisne Negro".
        """
        media = np.mean(sinal)
        std = np.std(sinal)
        anomalias = np.where(np.abs(sinal - media) > limiar_sigma * std)[0]
        return anomalias
