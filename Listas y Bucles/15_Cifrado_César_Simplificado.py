def cifrado_cesar(palabra):
    return "".join(chr(ord(letra) + 1) for letra in palabra)

print(cifrado_cesar("Python"))