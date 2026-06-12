import numpy as np
import pandas as pd

# Numpy da acceso a una amplia gama de algoritmos matemáticos y proporciona un nuevo tipo de dato: Array de Numpy
# Para aprovecharlo al máximo, es necesario también importar pandas

# Tipo de datos: Numpy fuerza todos los elementos a un mismo tipo, eligiendo el que puede representar todos los valores (upcasting)
# Ej: arr = np.array[1, "hola", 3.42] -> convierte todo a str

# OPERACIONES
ruta = "C:/Users/noeli/Desktop/Big Data IA/Numpy/Archivos/Ciudades_Visitadas_Latinoamerica_2023.csv"
df = pd.read_csv(ruta)

print(df)

# 1. PROMEDIO
# Promedio de población (con pandas sería así):
print(df["Población"].mean()) 
# Este número tiene decimales, pero necesitamos redondear la población: lo hacemos con numpy.
poblacion_media = np.round(df["Población"].mean())
print(f"La población media es: {poblacion_media}")

# 2. MÍNIMO
# El mínimo de visitantes sería:
minimo_visitantes = np.min(df["Visitantes"])
print(f"El número mínimo de visitantes es {minimo_visitantes}")

# 3. MÁXIMO
# El máximo de visitantes:
maximo_visitantes = np.max(df["Visitantes"])
print(f"El número máximo de visitantes es {maximo_visitantes}")
