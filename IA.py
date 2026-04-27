def pedir_datos():
    python = int(input("Nivel de Python (0-100): "))
    matematicas = int(input("Nivel de Matemáticas (0-100): "))
    experiencia = input("¿Tienes experiencia en IA? (si/no): ").lower() == "si"
    
    return python, matematicas, experiencia


def calcular_nivel(python, matematicas):
    return (python + matematicas) / 2


reglas = {
    "Acceso Total al laboratorio": lambda nivel, exp: nivel >= 85 and exp,
    "Acceso Limitado": lambda nivel, exp: nivel >= 70,
    "Acceso Denegado": lambda nivel, exp: True
}


def evaluar_con_reglas(nivel, experiencia, reglas_dict):
    for resultado, funcion in reglas_dict.items():
        if funcion(nivel, experiencia):
            return resultado


def sistema_ia():
    python, matematicas, experiencia = pedir_datos()
    
    nivel = calcular_nivel(python, matematicas)
    
    decision = evaluar_con_reglas(nivel, experiencia, reglas)
    
    print("\n--- RESULTADO ---")
    print(f"Nivel: {nivel:.2f}")
    print(f"Experiencia: {experiencia}")
    print(f"Decisión: {decision}")


sistema_ia()