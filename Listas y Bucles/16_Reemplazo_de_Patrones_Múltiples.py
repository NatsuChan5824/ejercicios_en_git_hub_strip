cadena_orig = "ABCDE"
sustituciones = {"A": "1", "E": "2"}
for clave, valor in sustituciones.items():
    cadena_orig = cadena_orig.replace(clave, valor)
print(cadena_orig)