datos = {"usuario": "Jose", "accion": "programar"}
plantilla = "Hola {usuario}, es hora de {accion}."
# Reemplazo dinámico manual sin .format() clásico
for clave, valor in datos.items():
    plantilla = plantilla.replace("{" + clave + "}", valor)
print(plantilla)