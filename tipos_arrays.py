import numpy as np

# Tipos de arrays en Numpy: deben contener datos del mismo tipo (recordar el upcasting sino lo son), y están indexados (de 0 a n)

# ARRAY UNIDIMENSIONAL 
array = np.array([1,2,3]) 
print(len(array)) # (tiene un largo de 3)
print(array.shape) # nos devuelve una sola tupla que contiene el largo (3), pero no el alto

# ARRAY BIDIMENSIONAL
array_2d = np.array([[1,2,3],[4,5,6]])
print(array_2d)
print(len(array_2d)) # Su largo es de 2, ya que tiene 2 elementos (2 conjuntos de 3 elementos)
print(array_2d.shape) # Su forma es de tupla (2,3), es decir, 2 filas y 3 columnas

