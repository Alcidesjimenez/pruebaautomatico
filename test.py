"""print("¡Hola Automation Tester!")

nombre= 'Alcides'
edad= 42
profesion= 'custodia'
print ("mi nombre es", nombre ,"mi edad es", edad ,"años", "mi profesion es", profesion)"""

"""nombre= input("ingrese su nombre")
edad= input("ingrese su edad")
profesion= input("ingrese su profesion")
print("mi nombre es",nombre,",","mi edad es",edad,",","años","mi profesion es",profesion)"""

"""contador = 0
for i in range(1, 21):
  if i % 2 == 0:
   contador += 1
print(i)"""

'''for i in range(10):
    if i % 2== 2:
        continue 
    print(i*2) 
# Imprime: 0, 1, 3, 4

try:
    valor = int(input("Ingresa un número entero: "))
    resultado = 10 / valor
    print(f"10 / {valor} = {resultado}")
except ZeroDivisionError:
    print("Error: División por cero.")
except ValueError:
    print("Error: Entrada inválida, no es un número entero.")
finally:
    print("Operación finalizada.")'''

#menu interactivo

'''def calculadora():
    """
    Función principal de la calculadora.
    Muestra un menú, pide dos números y realiza la operación seleccionada.
    """
    print("--- Que operacion te gustaria realizar ---")
    print("Elige una opción:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    while True:
        opcion = input("Ingresa el número de la operación (1-5): ")

        if opcion == '5':
            print("Saliendo de la calculadora. ¡Hasta la próxima!")
            break

        if opcion in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                
                if opcion == '1':
                    print(f"Resultado: {num1 + num2}")
                elif opcion == '2':
                    print(f"Resultado: {num1 - num2}")
                elif opcion == '3':
                    print(f"Resultado: {num1 * num2}")
                elif opcion == '4':
                    if num2 == 0:
                        print("Error: No se puede dividir por cero.")
                    else:
                        print(f"Resultado: {num1 / num2}")
            except ValueError:
                print("Error: Por favor, ingresa un número válido.")
        else:
            print("Opción no válida. Por favor, elige una opción del 1 al 5.")

# Llama a la función para iniciar la calculadora
calculadora()'''

'''def calculadora():
    """
    Función principal de la calculadora.
    Muestra un menú, pide dos números y realiza la operación seleccionada.
    """
    print("--- Calculadora interactiva ---")

    while True:
        print("\nElige una opción:")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Salir")

        opcion = input("Ingresa el número de la operación (1-5): ")

        if opcion == '5':
            print("Saliendo de la calculadora. ¡Hasta la próxima!")
            break
        
        # Validar la opción del menú
        if opcion not in ['1', '2', '3', '4']:
            print("Opción no válida. Por favor, elige una opción del 1 al 5.")
            continue # Vuelve al inicio del bucle para mostrar el menú de nuevo

        # Bloque try-except para manejar errores al ingresar números
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Error: Entrada no válida. Por favor, ingresa solo números.")
            continue # Si hay un error, volvemos a pedir la opción y los números

        # Realizar la operación con manejo específico para división por cero
        if opcion == '1':
            print(f"Resultado: {num1} + {num2} = {num1 + num2}")
        elif opcion == '2':
            print(f"Resultado: {num1} - {num2} = {num1 - num2}")
        elif opcion == '3':
            print(f"Resultado: {num1} * {num2} = {num1 * num2}")
        elif opcion == '4':
            # Manejo específico para la división por cero
            if num2 == 0:
                print("Error: No se puede dividir por cero.")
            else:
                print(f"Resultado: {num1} / {num2} = {num1 / num2}")
        
        # Opcional: Pausar para que el usuario vea el resultado antes de continuar
        input("\nPresiona Enter para continuar...")

# Llama a la función para iniciar la calculadora
calculadora()'''



