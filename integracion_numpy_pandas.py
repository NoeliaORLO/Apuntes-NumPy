import numpy as np
import pandas as pd

# 1. CONVERTIR DATAFRAMES A ARRAYS DE NUMPY (2 formas):
df = pd.DataFrame({"Impares":[1,3,5], "Pares":[2,4,6]})

# Atributo values
array_np1 = df.values
print(array_np1)

# Método to_numpy()
array_np2 = df.to_numpy()
print(array_np2)

# Pandas se basa en numpy, por lo que las operaciones de numpy se pueden aplicar directamente a las columnas o filas de un DataFrame
print(np.sqrt(df)) # devuelve la raíz cuadrada de los valores del DataFrame
print(np.max(df)) # devuelve el valor máximo del DataFrame (6)

# 2. CONVERTIR UN ARRAY DE NUMPY A UN DATAFRAME
df_desde_np = pd.DataFrame(array_np1, columns=["Col1","Col2"], index=["Fila1", "Fila2", "Fila3"])
print(df_desde_np) # cuando se convierte a DataFrame, pandas asigna automáticamente números a las filas y columnas
# Columns permite que nosotros modifiquemos el nombre de las columnas
# Index permite que nosotros modifiquemos el índice (etiqueta) de las filas
