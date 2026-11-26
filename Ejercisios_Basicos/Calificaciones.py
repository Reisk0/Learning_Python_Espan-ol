""""
Reto 1: Analizador de calificaciones

Vas a crear un programa que pida calificaciones y calcule estadísticas básicas.

Requisitos:

Pide al usuario cuántas calificaciones va a ingresar.
Con un ciclo, pide cada calificación y guárdalas en una lista.
Valida que cada calificación sea un número entre 0 y 100. Si no lo es (o si escribe letras), muestra un mensaje y vuelve a pedirla sin romper el programa.
Crea estas funciones, cada una con una sola responsabilidad:
calcular_promedio(calificaciones)
obtener_maxima(calificaciones)
obtener_minima(calificaciones)
contar_aprobadas(calificaciones) (aprobado = 70 o más)
Al final, muestra un resumen y un mensaje según el promedio:
90 o más: "Excelente"
70 a 89: "Aprobado"
Menos de 70: "Reprobado"
"""

def promedio(calificaciones_temp): 

    promedio_notas = sum(calificaciones_temp) / len(calificaciones_temp) 
    return promedio_notas

def nota_maxima(calificaciones_temp):

    nota_mayor = max(calificaciones_temp)
    return nota_mayor

def nota_menor(calificaciones_temp):

    nota_menor = min(calificaciones_temp)
    return nota_menor

calificaciones = []
Reprobadas = []
Aprobadas = []
Excelente = []


while True: 
    nota = input("Ingresa una nota entre el 0 - 100: ")
    nota = nota.strip()  # Elimina espacios en blanco al inicio y al final
    
    try: 
        nota = int(nota) 
    except ValueError:
        print("Ingresa solo notas entre 0 - 100")
        continue

    if nota < 0 or nota > 100:
        print("Ingresa solo notas entre 0 - 100")
        continue

    calificaciones.append(nota)

    while True:
        continuar = input("Desea ingresar otra nota? (s/n): ").strip().lower()
        if continuar in ("s", "n"):
            break
        print("Ingresa solo s o n")

    if continuar == "n":
        break
    

for puntaje in calificaciones:
    if puntaje < 70:
        Reprobadas.append(puntaje)
    elif 70 <= puntaje <= 89:
        Aprobadas.append(puntaje)
    else:
        Excelente.append(puntaje)

        

print("Tus calificaciones son: ", calificaciones)
print("Tus calificaciones reprobadas son: ", Reprobadas)
print("Tus calificaciones aprobadas son: ", Aprobadas)
print("Tus calificaciones excelentes son: ", Excelente)

    
llamar_promedio = promedio(calificaciones)
print(f"El promedio de tus calificaciones es de: {llamar_promedio:.2f}.")

llamar_mejor_nota = nota_maxima(calificaciones)
print(f"Tu mejor nota fue: {llamar_mejor_nota}.")

llamar_peor_nota = nota_menor(calificaciones)
print(f"Tu nota mas baja fue: {llamar_peor_nota}.")