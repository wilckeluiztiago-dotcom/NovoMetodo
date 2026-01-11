"""
Módulo de Constantes Universais do Método Estatístico Wilcke (MEW).
Autor: Luiz Tiago Wilcke
"""

import math

# Constante Universal de Wilcke (mathcal{W})
# Define a taxa base de decaimento de entropia em sistemas complexos
W_CONSTANTE = 1.618033988749895 * math.pi  # Phi * Pi - uma assinatura estética e matemática

# Fator de Acoplamento Fractal (sigma_alpha)
# Determina a intensidade da auto-semelhança em escalas transversais
FATOR_FRACTAL = 0.8732

# Limite de Caos Estável
# Ponto onde o sistema transita de estocástico para caótico determinístico
LIMITE_CAOS = 4.66920160910299  # Constante de Feigenbaum (delta) aproximada

# Parâmetros Padrão da Distribuição
ALPHA_PADRAO = 1.5  # Cauda pesada (Levy-stable range)
BETA_PADRAO = 0.5   # Assimetria positiva

# Códigos de Retorno
SUCESSO = 0
ERRO_CONVERGENCIA = -1
ERRO_SINGULARIDADE = -2
