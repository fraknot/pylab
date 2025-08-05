#! /usr/bin/python3

# EJERCICIO:
# - Crea un comentario en el código y coloca la URL del sitio web oficial del
#   lenguaje de programación que has seleccionado.
# - Representa las diferentes sintaxis que existen de crear comentarios
#   en el lenguaje (en una línea, varias...).
# - Crea una variable (y una constante si el lenguaje lo soporta).
# - Crea variables representando todos los tipos de datos primitivos
#   del lenguaje (cadenas de texto, enteros, booleanos...).
# - Imprime por terminal el texto: "¡Hola, [y el nombre de tu lenguaje]!"

# Sitio web de Python: https://www.python.org/

# Comentario de una línea

'''
Comentario de
varias líneas
'''

CONSTANTE_1 = 'Primer constante'
CONSTANTE_2 = 3000

# Tipos de datos
entero = 4800
flotante = 45.6
complejo = (41.6-11.3j)
booleano = True
nada = None
cadena = 'texto'
v_byte = b'Hola'
arreglobyte = bytearray(b'Hola')
lista = [1, 2.0, 'Tres']
tupla = (1, 2.0, 'Tres')
diccionario = {'nombre':'Juan', 'promedio':10}
conjunto = {1, False, 'María'}
conjunto_f = frozenset({1, False, 'María'})

print('')
print('¡Hola Python!')