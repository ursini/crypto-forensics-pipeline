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