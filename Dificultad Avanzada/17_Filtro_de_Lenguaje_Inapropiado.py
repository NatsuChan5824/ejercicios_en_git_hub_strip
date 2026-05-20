prohibidas = ["malo", "secreto", "prohibido"]
parrafo = "Este es un secreto muy malo y prohibido."
for p in prohibidas:
    parrafo = parrafo.replace(p, "*" * len(p))
print(parrafo)