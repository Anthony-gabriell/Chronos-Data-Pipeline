import pandas as pd

#leitura do arquivo
df = pd.read_csv("dados/chronos_raw.csv")

# remoção de duplicadas
df = df.drop_duplicates()

# preenchimento de nulos com media
df["temperatura_espacial_k"] = df["temperatura_espacial_k"].fillna(df["temperatura_espacial_k"].mean())

# removacao de linhas incoerentes com a analise
df.drop(df[df["radiacao_cosmica_msv"] < 0].index, inplace = True)
df.drop(df[df["velocidade_luz_percentual"] > 100].index, inplace = True)

# padronização de nomes strip e lower
df["agente"] = df["agente"].str.lower().str.strip()
df["local"] = df["local"].str.lower().str.strip()
df["anomalia_temporal"] = df["anomalia_temporal"].str.lower().str.strip()

# criacao de colunas para analise
df.eval( 'temperatura_celsius = temperatura_espacial_k - 273.15', inplace = True)
df.eval( 'anomalia_bool = anomalia_temporal == "sim"', inplace = True)

# agrupando por itens para analise
qtde_radiacao = (df.groupby("local")["radiacao_cosmica_msv"].mean())
qtde_energia = (df.groupby("agente")["energia_consumida_tj"].sum())
qtde_anomalia = df["anomalia_temporal"].value_counts().reset_index()

# exportacao dados tratados
df.to_csv("relatorio/chronos_raw_limpo.csv", index = False)
df.to_html("relatorio/chronos_raw.html", index = False)
qtde_anomalia.to_html("relatorio/qtde_anomalia.html")
qtde_energia.to_csv("relatorio/qtde_energia.csv")
qtde_radiacao.to_csv("relatorio/qtde_radiacao.csv")

print(df.shape)
