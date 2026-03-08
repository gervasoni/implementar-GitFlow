def saludar(nombre):
    if not nombre:
        return "Hola!"
    return f"Hola {nombre.strip()}!"