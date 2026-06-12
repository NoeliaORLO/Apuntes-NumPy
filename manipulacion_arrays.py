import numpy as np

x = [1,2,3]
y = [1,2,3]
z = [1,2,3]

a = [[1,2],[3,4]]
b = [[5,6],[7,8]]

# CONCATENACIÓN ARRAYS
arrays_concatenados = np.concatenate([x,y,z])
print(arrays_concatenados) # obtenemos un solo array con todos los arrays concatenados

# Para arrays de dos dimensiones, el argumento axis que permite especificar a lo largo de que eje debe concatenarse el resultado
array_2d_concat = np.concatenate([a,b], axis=1)
print(array_2d_concat) # los arrays se han concatenado uno al lado del otro (más columnas)
# Con axis = 0, los arrays se concatenarían uno debajo del otro (más filas)

# REORGANIZAR LA FORMA DEL ARRAY
print(array_2d_concat.shape) # tiene una forma de 2 filas y 4 columnas, pero podemos pedirle que se reorganice a 4 filas y 2 columnas:
array_reorganizado = array_2d_concat.reshape(4,2)
print(array_reorganizado) # ahora tenemos 4 filas y 2 columnas

# OPERACIONES CON ARRAYS -> BROADCASTING: la operación se aplica sobre cada elemento.
# Ej: un * 2 no repite la lista, sino que multiplica * 2 cada elemento.

# SUMA ARRAYS
array_sumado = array_reorganizado + array_reorganizado
print(array_sumado) # misma forma (4,2), pero cada uno de sus valores es ahora el doble

# MULTIPLICACIÓN ARRAYS
array_multiplicado = array_reorganizado * 2
print(array_multiplicado)

# RESTA ARRAYS
array_restado = array_reorganizado - 1
print(array_restado)

# DIVISIÓN ARRAYS
array_dividido = array_reorganizado / 2
print(array_dividido) # aquí aparecen floats devido a la división

# RAÍZ CUADRADA ARRAYS -> Método sqrt
raices = np.sqrt(array_multiplicado)
print(raices)