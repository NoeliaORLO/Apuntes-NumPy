import numpy as np

ruta = "C:/Users/noeli/Desktop/Big Data IA/Numpy/Archivos/medallas.csv"

# 1. IMPORTAR DATOS MEDIANTE np.genfromtxt()
# Los arrays de NumPy no soportan diferentes tipos de datos, a diferencia de los DataFrames de pandas.
# genfromtxt() permite manejar este problema con varios parámetros:

array = np.genfromtxt(ruta, delimiter=",", filling_values=0, skip_header=1, dtype=int)
print(array)

# delimiter = "," indica que el delimitador de los datos debe de ser la coma, ya que en nuestro archivo así están separados
# filling_values = 0 permite que los datosn nan se rellenen con 0. 
# Skip_header=1 permite que obviemos el encabezado. 
# dtype=int convierte los datos a int (numpy importa como float por defecto si encuentra nan)

# 2. EXPORTAR DATOS MEDIANTE 
array_ejemplo = np.array([[1,2,3], [4,5,6]])

ruta_salida = "C:/Users/noeli/Desktop/Big Data IA/Numpy/Archivos/mi_array.csv"

np.savetxt(ruta_salida, array_ejemplo, delimiter=",", fmt="%d") 
# delimiter="," separa los valores como coma (formato csv)
# fmt="%d" guarda los números como enteros (por defecto usa float en notación científica)