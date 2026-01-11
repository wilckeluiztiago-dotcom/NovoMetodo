# Método Estatístico Wilcke (MEW)

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0.0 Alpha

O **Método Estatístico Wilcke** é um framework matemático unificado desenhado para resolver problemas complexos em sistemas não-lineares, com aplicações que variam desde o mercado financeiro até a astrofísica.

---

## 🌌 Fundamentação Teórica

O método baseia-se na premissa de que a entropia em sistemas abertos não é apenas uma medida de desordem, mas um campo dinâmico que permeia o espaço-tempo fractal.

### Equação Fundamental de Wilcke
A evolução da densidade de probabilidade $P(x,t)$ em um sistema Wilckeano é dada por:

$$ \frac{\partial P}{\partial t} = -\mathcal{W} \nabla \cdot (P \mathbf{v}) + \sigma |\nabla P|^\alpha + \eta(t) $$

Onde:
- $\mathcal{W}$ é a **Constante Universal de Wilcke** ($\approx 5.08$).
- $\alpha$ é o expoente de fractalidade local.
- $\eta(t)$ é o ruído de Lévy (caudas pesadas).

### A Distribuição Wilcke
Para modelar eventos extremos ("Cisnes Negros"), o método introduz uma nova PDF:

$$ f(x; \alpha, \beta) = \frac{\mathcal{W}}{\Gamma(\alpha/\mathcal{W})} x^{\alpha-1} e^{-\beta x^{\mathcal{W}}} $$

Esta distribuição captura comportamentos que a Gaussiana ignora, sendo crucial para prever *crashes* na bolsa ou tempestades solares.

---

## 📦 Estrutura Modular (15 Módulos)

O software é dividido em 4 camadas:

### 1. Núcleo Matemático
- `core/constantes.py`: Define $\mathcal{W}$, $\phi$, etc.
- `core/distribuicao_wilcke.py`: Implementação da PDF/CDF especial.
- `core/motor_estocastico.py`: Gerador de ruído 1/f e multifractal.
- `core/kernel_espacial.py`: Métricas não-euclidianas para biologia/física.
- `core/otimizador.py`: Ajuste de parâmetros via Máxima Verossimilhança.

### 2. Ferramentas de Análise
- `analise/analise_sinal.py`: Transformada de Wilcke (Hilbert-Huang modificada).
- `analise/medidor_caos.py`: Cálculo de Expoentes de Lyapunov.
- `analise/stat_descritiva.py`: Estatística robusta para caudas pesadas.

### 3. Aplicações Práticas
- `aplicacoes/mercado_financeiro.py`: Previsão de risco e crashes.
- `aplicacoes/fisica_particulas.py`: Classificação de trajetórias no LHC.
- `aplicacoes/vento_solar.py`: Detecção de tempestades geomagnéticas.
- `aplicacoes/biologia_espacial.py`: Padrões de formigueiros e ecologia.

### 4. Utilidades
- `visualizacao/visualizador.py`: Gráficos "Cyberpunk" e atratores 3D.
- `utils/io_manager.py`: Manipulação de dados.
- `utils/relatorio.py`: Geração automática de reports.

---

## 🚀 Como Executar

O projeto inclui um script de demonstração que roda simulações de todos os módulos.

```bash
python3 main.py
```

Isso irá gerar:
1. `demo_economia_crash.png`: Gráfico da simulação de bolsa.
2. `demo_espaco_atrator.png`: Atrator da dinâmica solar.
3. `demo_biologia_mapa.png`: Mapa territorial das formigas.
4. `RELATORIO_FINAL_WILCKE.md`: Relatório completo dos achados.

---

## 📊 Exemplos de Aplicação

### Economia
O método detecta **volatilidade oculta** antes que ela se manifeste nos preços, permitindo hedging antecipado contra *Flash Crashes*.

### Biologia
Ao modelar formigueiros como **processos pontuais inibitórios**, o método determina se uma população está em competição saudável ou caminhando para o colapso por superpopulação.

### Física
Nos colisores, a **Curvatura de Wilcke** distingue mésons de bárions com maior precisão do que filtros de Kalman tradicionais em ambientes de alto ruído.

---

*Desenvolvido por Luiz Tiago Wilcke, 2026.*
