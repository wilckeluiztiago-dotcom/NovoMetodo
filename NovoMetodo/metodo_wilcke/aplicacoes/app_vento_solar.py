"""
Aplicação de Vento Solar e Clima Espacial.
Análise de turbulência magnetohidrodinâmica usando Expoentes de Wilcke.
Autor: Luiz Tiago Wilcke
"""

import numpy as np
from ..core.motor_estocastico import MotorEstocastico
from ..analise.medidor_caos import MedidorCaos

class AnalisadorVentoSolar:
    
    def __init__(self):
        # O vento solar é altamente turbulento e intermitente (Hurst ~ 0.4 a 0.6 variado)
        self.motor = MotorEstocastico(hurst=0.55)
        
    def simular_tempestade_solar(self, horas=24):
        """
        Gera dados sintéticos de velocidade do plasma e campo magnético Bz.
        """
        n_pontos = horas * 60 # Minuto a minuto
        
        # Velocidade: Base 400 km/s + flutuações
        velocidade = 400 + 100 * self.motor.gerar_ruido_fractal(n_pontos)
        
        # Campo Magnético Bz (Crucial para tempestades geomagnéticas)
        # Mais caótico
        bz = 5 * self.motor.gerar_ruido_fractal(n_pontos) 
        
        return velocidade, bz
    
    def calcular_indice_turbulencia(self, serie_bz):
        """
        Calcula o índice de turbulência baseado em estruturas coerentes.
        """
        # Intermitência via Curtose em janelas deslizantes
        janela = 60
        turbulencia = []
        for i in range(len(serie_bz) - janela):
            segmento = serie_bz[i:i+janela]
            # Usando uma medida simples de energia de alta frequência
            diffs = np.diff(segmento)
            turbulencia.append(np.mean(diffs**2))
            
        return np.mean(turbulencia)

    def prever_evento_carrington(self, serie_bz):
        """
        Usa o método de Caos para prever grandes eventos.
        Se o Lyapunov subir muito rápido, o sistema está instável.
        """
        lyap = MedidorCaos.expoente_lyapunov(serie_bz)
        alert = lyap > 0.5 # Limite arbitrário para exemplo
        return alert, lyap
