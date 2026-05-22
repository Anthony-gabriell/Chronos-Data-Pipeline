import pandas as pd
import numpy as np

df = pd.read_csv("relatorio/chronos_raw_limpo.csv")

#converter a coluna temperatura_espacial_k em array_numpy
temps = np.array(df["temperatura_espacial_k"])

media_temps = temps.mean()
minimo_temps = temps.min()
maximo_temps = temps.max()
desvio_temps = temps.std()

# normalizacao de temps
temps_norms = np.linalg.norm(temps)
normalizado = (temps - minimo_temps) / (maximo_temps - minimo_temps)

# matriz fator multiplicacao
fatorm = np.array([0.5, 1.2, 1.5])

matriz = temps * fatorm.reshape(3,1)

#converterndo radiacao_cosmica_msv em array
rads = np.array(df["radiacao_cosmica_msv"])

media_rads = rads.mean()
minimo_rads = rads.min()
maximo_rads = rads.max()
desvio_rads = rads.std()

# calculo de produto escalar
produto = np.dot(temps, rads)

print(matriz.shape)
print(matriz[0])
print(matriz[1])
print(matriz[2])
print(temps_norms)
print(normalizado.mean())
print(normalizado.min())
print(normalizado.max())
