import time
from datetime import datetime

def decorador(funcion):
    def nueva_funcion():
        print("Antes de ejecutar la funcion")
        
        inicio = datetime.now()
        print("Hora de inicio:", inicio)

        funcion()

        fin = datetime.now()
        print("Hora de fin:", fin)

        duracion = fin - inicio
        print("Duración:", duracion)

        print("Después de ejecutar la función")
    return nueva_funcion

@decorador
def saludar():
    print("Hola")
    time.sleep(200)  #lo que se demora en aparecer en terminal

saludar()