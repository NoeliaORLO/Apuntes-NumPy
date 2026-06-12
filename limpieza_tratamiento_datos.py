import numpy as np

# Tratamiento datos faltantes (np.nan)
array = np.array([1,2,np.nan,4,5])
print(array)

# 1. Comprobamos si hay un nan
print(np.isnan(array)) # nos indica mediante False y True si hay algún nan (True)

# Si hay un nan, no podemos ejecutar operaciones matemáticas como mean()
print(np.mean(array)) # da nan

# Pero, podemos usar np.nanmean() para obviar el nan
print(np.nanmean(array)) # da 3

# También hay otras funciones matemáticas con nan como np.nanmedian(), np.nanmax(), np.nansum(), etc.

# 2. Sustituimos los nan por otro valor mediante where
array_valido = np.where(np.isnan(array), 0, array) # np.where(CONDICION, VALOR SI SE CUMPLE, VALOR SI NO SE CUMPLE)
print(array_valido) # aquí en nan se pasa 0 ya que se ha cumplido la condición 

# # Una manera alternativa es usar indexación booleana directamente:
array_nulo = np.isnan(array) # array de true/false
array[array_nulo] = 0

# Otro ejemplo de sustitución de un nan usando el promedio del array
promedio = np.nanmean(array)
array_con_promedio = np.where(np.isnan(array), promedio, array)
print(array_con_promedio)

# Otro comportamiento de np.where es su modo búsqueda:
array_ejemplo = np.array([1,2,3,4,5,6,7,8,9,10])
array_filtrado = np.where(array_ejemplo > 5)  
print(array_filtrado)# devuelve una tupla con los índices donde se cumple la condición
print(array_filtrado[0][0]) # de esta manera accedo al primer índice del array (el 5)

# 3. Eliminar los nan
array_sin_nan = array[~np.isnan(array)]
print(array_sin_nan) # con el uso de la ~ delante de np.isnan(array) conseguimos que filtre todos los valores que no sean nan