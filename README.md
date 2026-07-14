# Crypto Forensics Pipeline

Pipeline de engenharia de dados que simula um ambiente completo de trading de criptomoedas, desde o cadastro de usuários até a detecção de operações institucionais e anômalas, utilizando **Pandas** e **NumPy**.

## 📌 Sobre o projeto

Este projeto simula, de ponta a ponta, um sistema de análise de dados financeiros:

- Geração de dados sintéticos de usuários, mercado (BTC, ETH, SOL) e ordens de compra/venda
- Cruzamento temporal entre ordens e preços de mercado
- Cálculo de indicadores técnicos (médias móveis, volatilidade, velas OHLC)
- Detecção de operações institucionais e anomalias estatísticas (possíveis fraudes)
- Relatórios consolidados de portfólio por usuário

O objetivo é demonstrar, na prática, técnicas avançadas de manipulação e transformação de dados com Pandas em um cenário próximo do real.

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Pandas** — manipulação, transformação e agregação de dados
- **NumPy** — geração de dados sintéticos e operações numéricas vetorizadas

## ⚙️ Funcionalidades

### 1. Cadastro de usuários (`pd.melt` + `Categorical`)
Geração de 50 usuários com faturamento anual (2023-2025) e perfil de risco, transformados de formato *wide* para *long*.

### 2. Simulação de mercado (`.rolling`, `.transform`, `.cumprod`)
Série temporal de preços para BTC, ETH e SOL via random walk multiplicativo, com cálculo de:
- Retorno percentual imediato
- Médias móveis rápida (10 períodos) e lenta (50 períodos)
- Volatilidade móvel (desvio padrão)
- Máximo histórico por ativo

### 3. Geração de ordens de trading
8.000 ordens simuladas de compra/venda, com distribuição realista de status (90% executadas, 6% rejeitadas, 4% parciais).

### 4. Cruzamento temporal (`pd.merge_asof`)
Junção de cada ordem ao preço de mercado vigente no momento exato da execução, respeitando a direção temporal (`backward`) e agrupando por ativo.

### 5. Velas de mercado (`.resample` + `.ohlc`)
Agregação da série de preços em candles de 15 minutos (Open, High, Low, Close).

### 6. Detecção de alertas e anomalias (`.query`)
- Identificação de operações institucionais (compras ≥ $100.000)
- Detecção de outliers severos via método IQR (Q3 + 3×IQR)

### 7. Relatório de portfólio (`.groupby` + `.agg`)
Consolidado por usuário e ativo: total de ordens, capital movimentado, preço médio de execução e retorno máximo capturado.

### 8. Matriz de correlação
Correlação de Pearson entre quantidade negociada, preço, volume financeiro e volatilidade.


## 📂 Estrutura do output

O script imprime no console 8 seções numeradas, cada uma representando uma camada do pipeline:

1. Formato relacional de cadastros
2. Histórico de mercado com métricas móveis
3. Sessões combinadas por proximidade temporal
4. Conversão para velas de mercado
5. Filtros de operações institucionais
6. Consolidado de portfólio
7. Forensics de execuções anômalas
8. Matriz de correlação de risco

## 👤 Autor

Leonardo Ursini
- GitHub: [ursini]
- LinkedIn: [https://www.linkedin.com/in/leonardo-ursini-1995362a4/]
