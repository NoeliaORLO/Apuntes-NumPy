import numpy as np

array1 = np.array([1,2,3])
array2 = np.array([[0], [10], [20], [30]]) # array bidimensional de 4 filas x 1 columna

# OPERACIONES ENTRE ARRAYS CON DIFERENTES FORMAS -> BROADCASTING
# NumPy expande automáticamente el array más pequeño para que encaje con el más grande

# 1. Suma
broadcast_suma = array2 + array1
print(broadcast_suma) 
# en la fila donde está el 0, se suma 0 a cada número (1,2,3)
# en la fila donde está el 10, se suma 10 a cada número (11,12,13)
# en la fila donde está el 20, se suma 20 a cada número (21,22,23)
# y en la fila donde está el 30, se suma 30 a cada número (31,32,33)

# Resta
broadcast_resta = array2 - array1
print(broadcast_resta)

# Multiplicación
broadcast_multi = array2 * array1
print(broadcast_multi)

# División 
broadcast_div = array2 / array1
print(broadcast_div)

# FUNCIONES UNIVERSALES (Ufunc): son funciones que operan en arrays de NumPy pero aplicándose elemento por elemento
a = np.array([1,2,3])
b = np.array([4,5,6])

resultado = np.add(a, b) # ADD: devuelve un solo array donde se han sumado los números según su posición -> a + b

resultado = np.subtract(a,b) # SUBSTRACT: resta elemento por elemento -> a - b

resultado = np.multiply(a,b) # MULTIPLY: multiplica elemento por elemento -> a * b

resultado = np.divide(a,b) # DIVIDE: divide elemento por elemento -> a / b

resultado = np.power(a,2 ) # POWER: eleva cada elemento a la potencia indicada -> a ** 2

resultado = np.mod(a,b) # MOD: devuelve el resto de la división elemento por elemento -> a % b

# UFUNCS sin operador directo
resultado = np.sqrt(a) # SQRT: devuelve la raíz cuadrada de cada elemento

resultado = np.maximum(a,b) # MAXIMUM: devuelve el mayor valor entre los dos arrays, elemento por elemento

resultado = np.exp(a) # EXP: devuelve cada número elevado a e

resultado = np.log(a) # LOG: devuelve el logaritmo natural de cada número
resultado = np.log2(a) # así devuelve el logaritmo para la base 2 (también existe para la base 10)

# Estas ufuncs son las básicas, pero hay muchas más: hemos visto las aritméticas, exponenciales y logarítimicas, pero también hay 
# trigonométricas, hiperbólicas, de comparación...