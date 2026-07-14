import pandas as pd
import numpy as np

np.random.seed(42)

print("="*90)
print("INICIALIZANDO FRAMEWORK AVANÇADO DE DATA ENGINEERING - CAMADAS CONSOLIDADAS")
print("="*90)

dados_fundos_pivotados = pd.DataFrame({
    "id_usuario": range(1001, 1051),
    "faturamento_2023": np.random.uniform(50000, 200000, 50).round(2),
    "faturamento_2024": np.random.uniform(70000, 350000, 50).round(2),
    "faturamento_2025": np.random.uniform(100000, 500000, 50).round(2),
    "perfil_risco": np.random.choice(["CONSERVADOR", "MODERADO", "AGRESSIVO"], 50)
})

df_cadastro_fundos = pd.melt(
    dados_fundos_pivotados,
    id_vars=["id_usuario", "perfil_risco"],
    value_vars=["faturamento_2023", "faturamento_2024", "faturamento_2025"],
    var_name="ano_fiscal",
    value_name="capital_inicial"
)
df_cadastro_fundos["ano_fiscal"] = df_cadastro_fundos["ano_fiscal"].str.extract(r'(\d+)').astype(int)

df_cadastro_fundos["perfil_risco"] = pd.Categorical(df_cadastro_fundos["perfil_risco"])

timestamps_mercado = pd.date_range("2026-01-01 09:00:00", periods=2000, freq="30s")
ativos = [("BTC", 65000), ("ETH", 3500), ("SOL", 150)]

lista_mercado = []
for ticker, preco_base in ativos:
    retornos_aleatorios = np.random.normal(0.00002, 0.0015, 2000)
    precos_calculados = preco_base * (1 + retornos_aleatorios).cumprod()
    
    df_ativo = pd.DataFrame({
        "timestamp": timestamps_mercado,
        "ticker": ticker,
        "preco_spot": precos_calculados.round(2)
    })
    
    lista_mercado.append(df_ativo)

df_mercado_master = pd.concat(lista_mercado).sort_values("timestamp")

df_ativo["retorno_imediato"] = df_ativo["preco_spot"].pct_change()
    
df_ativo["media_movel_rapida"] = df_ativo["preco_spot"].rolling(window=10).mean()
df_ativo["media_movel_lenta"] = df_ativo["preco_spot"].rolling(window=50).mean()
df_ativo["volatilidade_movel"] = df_ativo["preco_spot"].rolling(window=20).std()
df_ativo["max_historico_ativo"] = df_ativo.groupby("ticker")["preco_spot"].transform("max")

timestamps_ordens = np.random.choice(timestamps_mercado, 8000) + pd.to_timedelta(np.random.randint(1, 29, 8000), unit='s')

df_ordens_brutas = pd.DataFrame({
    "id_ordem": range(1, 8001),
    "id_usuario": np.random.randint(1001, 1051, 8000),
    "timestamp": pd.to_datetime(timestamps_ordens),
    "ticker": np.random.choice(["BTC", "ETH", "SOL"], 8000),
    "quantidade_tokens": np.random.uniform(0.05, 3.0, 8000).round(4),
    "direcao": np.random.choice(["BUY", "SELL"], 8000),
    "status": np.random.choice(["FILLED", "REJECTED", "PARTIAL"], 8000, p=[0.90, 0.06, 0.04])
}).sort_values("timestamp")

df_ordens_brutas = df_ordens_brutas.drop_duplicates(subset=["id_ordem"])

df_pipeline = pd.merge_asof(
    df_ordens_brutas,
    df_mercado_master,
    on="timestamp",
    by="ticker",
    direction="backward"
)

df_pipeline["volume_financeiro_usd"] = (df_pipeline["quantidade_tokens"] * df_pipeline["preco_spot"]).round(2)

df_mercado_master.set_index("timestamp", inplace=True)
velas_15m_mercado = (
    df_mercado_master.groupby("ticker")["preco_spot"]
    .resample("15Min")
    .ohlc()
    .reset_index()
)
df_mercado_master.reset_index(inplace=True)

alertas_institucionais = df_pipeline.query(
    "volume_financeiro_usd >= 100000 and status == 'FILLED' and direcao == 'BUY'"
)

q1, q3 = df_pipeline["volume_financeiro_usd"].quantile(0.25), df_pipeline["volume_financeiro_usd"].quantile(0.75)
iqr = q3 - q1
limite_anomalia = q3 + (3.0 * iqr)

df_fraudes_rede = df_pipeline.query("volume_financeiro_usd > @limite_anomalia")

relatorio_portfolios = (
    df_pipeline.query("status == 'FILLED'")
    .groupby(["id_usuario", "ticker"])
    .agg(
        total_ordens=("id_ordem", "count"),
        tokens_acumulados=("quantidade_tokens", "sum"),
        capital_movimentado_usd=("volume_financeiro_usd", "sum"),
        preco_medio_execucao=("preco_spot", "mean"),
        compras_realizadas=("direcao", lambda x: (x == "BUY").sum()),
        retorno_maximo_pego=("retorno_imediato", "max")
    )
    .round(4)
    .reset_index()
    .sort_values(by="capital_movimentado_usd", ascending=False)
)

matriz_corr_avancada = df_pipeline[["quantidade_tokens", "preco_spot", "volume_financeiro_usd", "volatilidade_movel"]].corr()

print("\n" + "📊" * 3 + " 1. FORMATO RELACIONAL DE CADASTROS (PD.MELT + CATEGORICAL) " + "📊" * 3)
print(df_cadastro_fundos.head(5).to_string(index=False))

print("\n" + "📈" * 3 + " 2. HISTÓRICO DE MERCADO COM MÉTRICAS MÓVEIS (.ROLLING + .TRANSFORM) " + "📈" * 3)
print(df_mercado_master.dropna().query("ticker == 'BTC'").head(4).to_string(index=False))

print("\n" + "⚡" * 3 + " 3. SESSÕES COMBINADAS POR TIME-MATCHING PROXIMIDADE (PD.MERGE_ASOF) " + "⚡" * 3)
print(df_pipeline[["timestamp", "ticker", "direcao", "preco_spot", "volume_financeiro_usd"]].head(5).to_string(index=False))

print("\n" + "🕯️" * 3 + " 4. CONVERSÃO DE ESCALA TEMPORAL PARA VELAS DE MERCADO (.RESAMPLE OHLC) " + "🕯️" * 3)
print(velas_15m_mercado.query("ticker == 'BTC'").head(4).to_string(index=False))

print("\n" + "🐳" * 3 + " 5. FILTROS DINÂMICOS DE OPERAÇÕES INSTITUCIONAIS (.QUERY) " + "🐳" * 3)
if not alertas_institucionais.empty:
    print(alertas_institucionais[["id_ordem", "id_usuario", "ticker", "volume_financeiro_usd"]].head(4).to_string(index=False))
else:
    print("Nenhuma transação institucional mapeada no intervalo atual.")

print("\n" + "💎" * 3 + " 6. CONSOLIDADO DE PORTFÓLIO DOS CORRETORES (GROUPBY + CUSTOM AGG) " + "💎" * 3)
print(relatorio_portfolios.head(6).to_string(index=False))

print("\n" + "🚨" * 3 + " 7. FORENSICS: EXECUÇÕES ANÔMALAS DETECTADAS (MÉTRICA DE OUTLIER IQR) " + "🚨" * 3)
print(f"Linha de corte para volumes fora da normalidade de mercado: ${limite_anomalia:,.2f}")
print(f"Volume total de ordens classificadas como anomalias severas: {len(df_fraudes_rede)}")

print("\n" + "🔢" * 3 + " 8. MATRIZ DE CORRELAÇÃO DE RISCO QUANTITATIVO " + "🔢" * 3)
print(matriz_corr_avancada.round(4))

print("\n" + "="*90)
print(f"Pipeline concluído. {len(df_pipeline)} ordens processadas e cruzadas com telemetria.")
print("="*90)