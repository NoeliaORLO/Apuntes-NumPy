import numpy as np
import time # módulo de la librería de Python que permite trabajar con el tiempo

mi_array = np.array([1,2,3,4,5])

print(mi_array)
print(type(mi_array))
# Esta "lista" es un tipo de objeto numpy array. 
# Se diferencia principalmente en la rapidez con que recorre sus elementos. Ejemplo de su rapidez:
lista_grande = list(range(1000000))
array_grande = np.array(lista_grande)

print(type(lista_grande))
print(type(array_grande))

# Vamos a usar time para averiguar cuanto tiempo tarda en ejecutarse cada código (benchmark)
# LISTA
inicio_lista = time.time() # Esto crea una marca de tiempo que mide el inicio
for i in lista_grande:
    i ** 2
fin_lista = time.time() # Esto crea una marca de tiempo que mide el final
print("Tiempo lista: ", fin_lista - inicio_lista) # 0.12098.... segundos

# ARRAY
inicio_array = time.time()
array_grande ** 2
fin_array = time.time()
print("Tiempo array: ", fin_array - inicio_array) # 0.00344.... segundos

# De aquí se desprende que trabajar con arrays de numpy en grandes cantidades de datos es mejor que trabajar con listas ordinarias.