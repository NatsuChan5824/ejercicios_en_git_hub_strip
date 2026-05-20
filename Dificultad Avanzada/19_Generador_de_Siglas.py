org = "Organización de las Naciones Unidas"
siglas = "".join(palabra[0].upper() for palabra in org.split() if len(palabra) > 3)
print(f"Siglas: {siglas}")