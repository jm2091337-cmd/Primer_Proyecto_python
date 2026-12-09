#Servicios estudiantiles

nota1 = 0
nota2 = 0
nota3 = 0
promedio = 0
registrado = False


# 1. Funcion para registrar estudiante
def registrar_estudiante():
    global nombre, nota1, nota2, nota3, registrado

    nombre = input("Ingrese el nombre del estudiante: ")

    nota1 = float(input("Ingrese la primera calificacion: "))
    nota2 = float(input("Ingrese la segunda calificacion: "))
    nota3 = float(input("Ingrese la tercera calificacion: "))

    registrado = True

    print("\nEstudiante registrado correctamente.")


# 2. Funcion para calcular promedio
def calcular_promedio():
    global promedio

    if registrado:
        promedio = (nota1 + nota2 + nota3) / 3
        print(f"El promedio es: {promedio:.2f}")
    else:
        print("Primero debe registrar un estudiante.")


# 3. Funcion para verificar estado academico
def verificar_estado():
    if registrado:
        calcular_promedio()

        if promedio >= 70:
            print("Estado academico: APROBADO")
        else:
            print("Estado academico: REPROBADO")
    else:
        print("Primero debe registrar un estudiante.")


# 4. Funcion para mostrar resumen
def mostrar_resumen():
    if registrado:
        calcular_promedio()

        print("\n===== RESUMEN DEL ESTUDIANTE =====")
        print("Nombre:", nombre)
        print("Primera nota:", nota1)
        print("Segunda nota:", nota2)
        print("Tercera nota:", nota3)
        print(f"Promedio: {promedio:.2f}")

        if promedio >= 70:
            print("Estado academico: APROBADO")
        else:
            print("Estado academico: REPROBADO")

        print("=================================")
    else:
        print("Primero debe registrar un estudiante.")


# 5. Menu principal
def menu():
    opcion = 0

    while opcion != 5:

        print("\n===== MENU PRINCIPAL =====")
        print("1. Registrar estudiante")
        print("2. Calcular promedio")
        print("3. Verificar estado academico")
        print("4. Mostrar resumen")
        print("5. Salir")

        opcion =int(input("Seleccione una opcion: "))

        if opcion == 1:
            registrar_estudiante()

        elif opcion == 2:
            calcular_promedio()

        elif opcion == 3:
            verificar_estado()

        elif opcion == 4:
            mostrar_resumen()

        elif opcion == 5:
            print("Gracias por utilizar el programa.")

        else:
            print("Opcion no valida. Intente nuevamente.")
menu()



