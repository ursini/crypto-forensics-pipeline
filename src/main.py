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