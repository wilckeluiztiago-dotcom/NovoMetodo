"""
Script Principal de Demonstração do Método Estatístico Wilcke (MEW).
Executa simulações para Economia, Física, Espaço e Biologia.
Autor: Luiz Tiago Wilcke
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from metodo_wilcke.aplicacoes.app_economia import AnaliseBolsaWilcke
from metodo_wilcke.aplicacoes.app_particulas import ClassificadorParticulas
from metodo_wilcke.aplicacoes.app_vento_solar import AnalisadorVentoSolar
from metodo_wilcke.aplicacoes.app_formigueiros import ModeloFormigueiros
from metodo_wilcke.visualizacao.visualizador import VisualizadorWilcke
from metodo_wilcke.utils.relatorio import RelatorioWilcke

def demo_economia():
    print("--- Iniciando Demo Economia: Bolsa de Valores ---")
    app = AnaliseBolsaWilcke()
    
    # Simular Crash
    serie = app.simular_cenario_crash(preco_atual=100.0, dias=500)
    risco = app.calcular_risco_wilcke(serie)
    
    fig = VisualizadorWilcke.plotar_serie_fractal(range(len(serie)), serie, titulo=f"Simulação de Crash Wilcke (Risco={risco:.4f})")
    VisualizadorWilcke.salvar_grafico(fig, "demo_economia_crash.png")
    print(f"Risco Calculado: {risco:.4f}")
    return serie, risco

def demo_particulas():
    print("\n--- Iniciando Demo Física: Colisor de Partículas ---")
    clas = ClassificadorParticulas()
    
    # Simular trajetória curva (elétron num campo magnético) + ruído quântico
    t = np.linspace(0, 10, 100)
    x = np.cos(t)
    y = np.sin(t)
    z = t * 0.1
    pontos = np.column_stack((x, y, z))
    
    curvatura = clas.analisar_trajetoria(pontos)
    tipo = clas.identificar_particula(curvatura)
    
    print(f"Curvatura Wilcke: {curvatura:.4f}")
    print(f"Partícula Identificada: {tipo}")
    return tipo

def demo_vento_solar():
    print("\n--- Iniciando Demo Espaço: Vento Solar ---")
    app = AnalisadorVentoSolar()
    
    vel, bz = app.simular_tempestade_solar(horas=48)
    alerta, lyap = app.prever_evento_carrington(bz)
    
    fig = VisualizadorWilcke.plotar_espaco_fase(bz[:1000], titulo=f"Atrator Caótico do Campo Magnético (Lyap={lyap:.2f})")
    VisualizadorWilcke.salvar_grafico(fig, "demo_espaco_atrator.png")
    
    status = "PERIGO: TEMPESTADE GEOMAGNÉTICA" if alerta else "Estável"
    print(f"Expoente de Lyapunov: {lyap:.4f} -> {status}")
    return status

def demo_formigueiros():
    print("\n--- Iniciando Demo Biologia: Distribuição de Colônias ---")
    bio = ModeloFormigueiros(largura_terreno=100, altura_terreno=100)
    colonias = bio.semear_colonias(n_colonias=200)
    padrao = bio.analisar_padrao_espacial()
    
    # Plotar mapa
    colonias = np.array(colonias)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.scatter(colonias[:, 0], colonias[:, 1], color='#ff00ff', s=50, alpha=0.7, edgecolors='white')
    ax.set_title(f"Mapa de Formigueiros - Padrão: {padrao}")
    VisualizadorWilcke.salvar_grafico(fig, "demo_biologia_mapa.png")
    
    print(f"Colônias Sobreviventes: {len(colonias)}")
    print(f"Análise Espacial: {padrao}")
    return padrao

def main():
    relatorio = RelatorioWilcke()
    
    # Executar demos
    res_econ = demo_economia()
    relatorio.adicionar_secao("Economia", f"Simulação de Crash detectou risco de {res_econ[1]:.4f}.\nVeja gráfico em anexo.")
    relatorio.adicionar_imagem("demo_economia_crash.png", "Simulação de Crash de Mercado com Cisne Negro")
    
    res_part = demo_particulas()
    relatorio.adicionar_secao("Física de Partículas", f"O classificador identificou a trajetória como: **{res_part}**.")
    
    res_solar = demo_vento_solar()
    relatorio.adicionar_secao("Clima Espacial", f"Monitoramento de Vento Solar: **{res_solar}**.")
    relatorio.adicionar_imagem("demo_espaco_atrator.png", "Reconstrução do Atrator Caótico do Plasma")
    
    res_bio = demo_formigueiros()
    relatorio.adicionar_secao("Biologia Espacial", f"Distribuição de Formigueiros classificada como: **{res_bio}**.")
    relatorio.adicionar_imagem("demo_biologia_mapa.png", "Mapa de Competição Territorial")
    
    relatorio.salvar("RELATORIO_FINAL_WILCKE.md")
    print("\n--- Processamento Concluído. Relatório Gerado. ---")

if __name__ == "__main__":
    main()
