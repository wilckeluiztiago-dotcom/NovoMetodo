"""
Módulo de Visualização Avançada.
Gera gráficos complexos para ilustrar os resultados do Método Wilcke.
Autor: Luiz Tiago Wilcke
"""

import matplotlib.pyplot as plt
import numpy as np

class VisualizadorWilcke:
    
    @staticmethod
    def plotar_serie_fractal(tempo, serie, titulo="Série Temporal Fractal"):
        """
        Plota uma série temporal com estilo 'Cyberpunk'.
        """
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Gradiente simulado (várias linhas com alpha)
        ax.plot(tempo, serie, color='#00ff41', linewidth=1.5, alpha=0.8, label='Sinal Wilcke')
        
        # Glow effect
        for n in range(2, 6):
            ax.plot(tempo, serie, color='#00ff41', linewidth=2 + 2*n, alpha=0.05)
            
        ax.set_title(titulo, fontsize=16, color='white')
        ax.grid(True, linestyle='--', alpha=0.3)
        ax.legend()
        
        return fig

    @staticmethod
    def plotar_espaco_fase(serie, titulo="Espaço de Fase de Wilcke"):
        """
        Plota o atrator estranho reconstruído.
        """
        plt.style.use('dark_background')
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')
        
        # Reconstrução com delay (tau=1)
        x = serie[:-2]
        y = serie[1:-1]
        z = serie[2:]
        
        # Cor baseada na velocidade
        velocidade = np.abs(np.diff(x))
        velocidade = np.append(velocidade, velocidade[-1])
        
        sc = ax.scatter(x, y, z, c=velocidade, cmap='plasma', s=2, alpha=0.6)
        
        ax.set_title(titulo)
        ax.set_xlabel('X(t)')
        ax.set_ylabel('X(t+1)')
        ax.set_zlabel('X(t+2)')
        
        return fig
    
    @staticmethod
    def salvar_grafico(fig, nome_arquivo):
        fig.savefig(nome_arquivo, dpi=300, bbox_inches='tight')
        plt.close(fig)
