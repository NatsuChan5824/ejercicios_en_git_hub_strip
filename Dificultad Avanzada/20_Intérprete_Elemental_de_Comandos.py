while True:
    comando = input("Ingrese comando (LOG:mensaje o EXIT): ")
    if comando.startswith("EXIT"):
        print("Saliendo...")
        break
    elif comando.startswith("LOG:"):
        print(f"Contenido: {comando[4:]}")