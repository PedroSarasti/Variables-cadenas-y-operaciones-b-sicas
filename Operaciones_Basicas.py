#Objetivo: manipular strings, concatenación, slicing y formateo.

Text = "BusaCorp"

print(Text.upper())         #BUSACORP
print(Text.lower())         #busacorp
print(Text[1])              #'u' (indexing)
print(Text[2:5])            #'saC' (slicing start:stop)
print(len(Text))            #Longitud

# Formateo moderno
version = 3.11
print(f"Aprendiendo Python {version}")

#Reto: escribe una función que reciba una cadena y devuelva si es palíndroma (ignorar mayúsculas y espacios).

print("Ingresa una palabra para saber si es palíndroma")
Text1 = input("Escribe la palabra: ")

def es_palindromo(t):
    t = ''.join(t.lower().split())
    return t == t[::-1]

print(es_palindromo(Text1))