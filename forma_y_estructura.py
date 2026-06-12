import numpy as np

array = np.array([1,2,3,4,5,6,7,8,9])

print(array.shape)

# 1. Transformar un array unidimensional en bidimensional:
array_bidimensional = array.reshape(3,3)
print(array_bidimensional)

# Se usa el -1 para que NumPy calcula esa dimensión, y es útil cuando no se sabe cuantas filas o columnas va a tener el resultado.
# No se puede usar -1 en ambas dimensiones, ya que entonces Numpy no tiene la suficiente información para calcular nada.
array_mod2 = array.reshape(-1,3)
print(array_mod2) 

# 2. Transformar un array bidimensional en unidimensional mediante flatten y ravel:
# Flatten crea una copia aplanada del array original. Modificarla NO afecta al original.
array_flatten = array_bidimensional.flatten()
print(array_flatten)

# Ravel crea una vista aplanada del array original. Modificarla SÍ afecta al original. Es más eficiente en memoria y más rápido que flatten.
array_ravel = array_bidimensional.ravel() 

# TRANSPONER (cambiar filas por columnas y viceversa)
array_transpuesto = array_mod2.transpose()
print(array_transpuesto) # ahora el 1,2,3 está vertical, siendo una columna en vez de una fila

