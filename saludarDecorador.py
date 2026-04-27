def decorador(funcion):
    def nueva_funcion():
        print("Antes de ejecutar la funcion")
        funcion()
        print("Despues de ejecutar la funcion")
    return nueva_funcion

@decorador
def saludar():
    print("Hola")

saludar()