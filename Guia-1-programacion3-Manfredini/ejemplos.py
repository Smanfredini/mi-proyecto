def saludar(nombre):
    return "Hola, " + nombre
resultado = saludar("Ana")
print(resultado)


nombre = input("¿Cómo te llamás? ")
edad = int(input("¿Cuántos años tenés? "))
print("Tenés", edad, "años")



numero = int(input("Ingresá un número: "))
if numero > 0:
print("Es positivo")
elif numero < 0:
print("Es negativo")
else:
print("Es cero")



print(10 % 2) # 0 → 10 es múltiplo de 2
print(10 % 3) # 1 → 10 NO es múltiplo de 3
# Para saber si n es múltiplo de x:
if n % x == 0:
print("Es múltiplo")



# Repetir n veces con range()
for i in range(5):
print(i) # imprime 0, 1, 2, 3, 4
# Recorrer una lista
frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
print(fruta)
# Recorrer un string letra por letra
for letra in "hola":
print(letra)



contador = 0
while contador < 3:
print("Vuelta", contador)
contador += 1




numeros = [8, 12, 9, 45]
print(numeros[0]) # 8 → primer elemento
print(numeros[1]) # 12 → segundo elemento
print(len(numeros)) # 4 → cantidad de elementos
# Recorrer con índice usando enumerate()
for indice, valor in enumerate(numeros):
print(indice, valor)




palabra = "neuquen"
print(len(palabra)) # 7 → longitud
print(palabra[0]) # 'n' → primer carácter
print(palabra[-1]) # 'n' → último carácter
print(palabra[::-1]) # 'neuquen' → palabra al revés
# Métodos útiles
print("Hola".lower()) # 'hola'
print("Hola".upper()) # 'HOLA'



int("123") # string → entero: 123
str(123) # entero → string: "123"
float("3.14") # string → decimal: 3.14

numero = 1234
for digito in str(numero):
print(digito) # imprime 1, 2, 3, 4 por separado


numeros = [5, 2, 8, 1, 9]
# sorted() devuelve una lista nueva ordenada (no modifica la original)
ordenada = sorted(numeros, reverse=True) # de mayor a menor
print(ordenada) # [9, 8, 5, 2, 1]
# .sort() ordena la lista en el lugar (modifica la original)
numeros.sort(reverse=True)
print(numeros) # [9, 8, 5, 2, 1]



print(abs(-3)) # 3
print(abs(5)) # 5
print(abs(3-5)) # 2
print(abs(5-3)) # 2




# 1. Definir la función que resuelve el problema
def mi_funcion(parametro):
# lógica aquí
return resultado
# 2. Pedir datos al usuario
dato = input("Ingresá algo: ")
# 3. Llamar a la función y mostrar el resultado
resultado = mi_funcion(dato)
print(resultado)