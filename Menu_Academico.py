#Menu academico
opcion =0 

while opcion != 4:
    print("===== MENU ACADEMICO =====")
    print("1. Calcular promedio ")
    print("2. Verifica si aprobo o reprobo ")
    print("3. Mensaje Despedida ")
    print("4. Salir ")

    opcion= int(input("Seleccione una opcion: "))

    if opcion ==1:
       nota1= float(input("Ingrese nota 1: "))
       nota2= float(input("Ingrese nota 2: "))
       nota3= float(input("Ingrese nota 3: "))
       promedio= (nota1 + nota2 + nota3)/3
       print("Su promedio es de: ",promedio)

    elif opcion == 2:
        promedio = float(input("Ingrese promedio de Estudiante: "))
        if promedio >= 70:
            print("=== Aprobado ===")
        else:
            print("=== Reprobado ===")

    elif opcion == 3:
        print("Muchas gracias por llevar nuestro curso, ¡Nos vemos el proximo año!")

    elif opcion == 4:
        print ("Saliendo...")

    else: 
        print("Opcion incorrecta, intente nuevamente")
        

