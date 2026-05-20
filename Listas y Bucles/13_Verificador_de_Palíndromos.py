frase_pal = input("Ingresa una frase: ").replace(" ", "").lower()
es_palindromo = frase_pal == frase_pal[::-1]
print(f"¿Es palíndromo?: {es_palindromo}")