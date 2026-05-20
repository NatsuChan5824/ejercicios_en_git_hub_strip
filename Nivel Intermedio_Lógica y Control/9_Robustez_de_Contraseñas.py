password = input("Define tu contraseña: ")
es_valida = len(password) >= 8 and "clave" not in password and "123" not in password
print(f"¿Contraseña segura?: {es_valida}")