"""
Motor Estocástico Fractal.
Gera séries temporais com memória de longo alcance e propriedades multifractais.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from .constantes import FATOR_FRACTAL, LIMITE_CAOS

class MotorEstocastico:
    """
    Gerador de processos estocásticos avançados baseados em Movimento Browniano Fracionário (fBm)
    modificado pela Dinâmica de Wilcke.
    """
    
    def __init__(self, hurst=0.7, seed=None):
        """
        Inicializa o motor.
        hurst: Expoente de Hurst (0.5 = aleatório, >0.5 = persistente/tendência, <0.5 = antipersistente)
        """
        self.h = hurst
        if seed is not None:
            np.random.seed(seed)
            
    def gerar_ruido_fractal(self, n_pontos):
        """
        Gera Ruído Gaussiano Fracionário (fGn) usando o método de Davies-Harte ou Spectral.
        Aqui implementamos uma aproximação espectral eficiente.
        """
        # Método espectral simples para fGn (aproximado)
        frequencias = np.fft.fftfreq(n_pontos)[1:]
        espectro_potencia = np.zeros(n_pontos, dtype=complex)
        
        # Lei de potência para o espectro: P(f) ~ 1 / f^beta
        # beta = 2H - 1 para ruído (fGn)
        beta = 2 * self.h - 1
        
        frequencias_positivas = frequencias[:n_pontos//2]
        
        # Fase aleatória
        fases = np.random.uniform(0, 2*np.pi, len(frequencias_positivas))
        
        # Amplitude baseada no espectro
        amplitudes = (np.abs(frequencias_positivas) ** (-beta/2.0))
        # Adicionar a modulação não-linear de Wilcke nas altas frequências
        amplitudes *= (1 + FATOR_FRACTAL * np.sin(frequencias_positivas * LIMITE_CAOS))
        
        espectro_potencia[1:len(frequencias_positivas)+1] = amplitudes * np.exp(1j * fases)
        
        # Simetria para garantir sinal real
        espectro_potencia[-len(frequencias_positivas):] = np.conj(espectro_potencia[1:len(frequencias_positivas)+1][::-1])
        
        ruido = np.fft.ifft(espectro_potencia).real
        
        # Normalizar
        ruido = (ruido - np.mean(ruido)) / np.std(ruido)
        return ruido

    def simular_caminhada(self, n_pontos, x0=100.0, volatilidade=0.02, deriva=0.0):
        """
        Simula uma caminhada aleatória geométrica fracionária (para preços, por exemplo).
        """
        ruido = self.gerar_ruido_fractal(n_pontos)
        caminhada = np.zeros(n_pontos)
        caminhada[0] = x0
        
        for t in range(1, n_pontos):
            # Retorno logarítmico com componente fractal
            retorno = deriva + volatilidade * ruido[t]
            caminhada[t] = caminhada[t-1] * np.exp(retorno)
            
        return caminhada
