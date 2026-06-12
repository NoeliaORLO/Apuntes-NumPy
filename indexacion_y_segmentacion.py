import numpy as np

# Acceso a elementos específicos del array a través de la indexación y slicing

array1d = np.array([1,2,3,4,5])
array2d = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(array2d.shape)

# Acceso mediante índices 
print(array1d[0]) # primer elemento de un array unidimensional
print(array2d[0][0]) # primer elemento del primer elemento de un array bidimensional
print(array2d[0,0]) # también se puede escribir así

# Slicing
print(array1d[1:4]) # recibo los elementos 2,3 y 4
print(array2d[1, :]) # recibo la segunda fila (4,5,6)
print(array2d[1, 1:3]) # recibo de la segunda fila, los elementos 5 y 6
print(array2d[:, [1]]) # recibo de todas las filas el contenido de su índice 1 -> array de una dimensión
print(array2d[:2, :2]) # recibo de las filas 1 y 2, los valores de los índices 0 y 1 ([1,2], [4,5])

# También se puede hacer con indexación booleana
print(array1d > 3) # imprime False o True dependiendo de si la condición se cumple o no en cada valor (se cumple en el 4 y el 5)
print(array2d % 2 == 0) # imprime True si el número es par o False si es impar

