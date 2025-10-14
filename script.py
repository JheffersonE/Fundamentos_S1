import os

def limpiar_consola():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_area_perimetro():
    while True:
        print("¿Qué desea calcular?")
        print("1. Área")
        print("2. Perímetro")
        opcion = input("Seleccione opción: ")
        if opcion in ('1','2'):
            return opcion
        else:
            limpiar_consola()
            print("Opción inválida, intente de nuevo.\n")

def CUADRADO():
    lado = int(input("Longitud del lado: "))
    A = lado ** 2
    P = 4 * lado
    return A, P

def RECTANGULO():
    base = int(input("Base: "))
    altura = int(input("Altura: "))
    A = base * altura
    P = 2 * (base + altura)
    return A, P

def TRIANGULO():
    base = int(input("Base: "))
    altura = int(input("Altura: "))
    lado1 = int(input("Lado 1: "))
    lado2 = int(input("Lado 2: "))
    lado3 = int(input("Lado 3: "))
    A = (base * altura) / 2
    P = lado1 + lado2 + lado3
    return A, P

def TRAPECIO():
    BaseMayor = int(input("Base Mayor: "))
    BaseMenor = int(input("Base Menor: "))
    Altura = int(input("Altura: "))
    Lado1 = int(input("Lado 1: "))
    Lado2 = int(input("Lado 2: "))
    A = ((BaseMayor + BaseMenor) / 2) * Altura
    P = BaseMayor + BaseMenor + Lado1 + Lado2
    return A, P

def menu_principal():
    while True:
        print("=== Menú de figuras geométricas ===")
        print("1. Cuadrado")
        print("2. Rectángulo")
        print("3. Triángulo")
        print("4. Trapecio")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == '0':
            print("Saliendo del programa...")
            break

        if opcion not in ('1','2','3','4'):
            limpiar_consola()
            print("Opción inválida. Intente nuevamente.\n")
            continue

        limpiar_consola()
        tipo_calculo = menu_area_perimetro()
        limpiar_consola()

        # Llamar función correcta
        if opcion == '1':
            A, P = CUADRADO()
        elif opcion == '2':
            A, P = RECTANGULO()
        elif opcion == '3':
            A, P = TRIANGULO()
        elif opcion == '4':
            A, P = TRAPECIO()

        # Mostrar resultado según el cálculo seleccionado
        if tipo_calculo == '1':
            print(f"El área es: {A} cm²\n")
        else:
            print(f"El perímetro es: {P} cm\n")

        # Preguntar si desea continuar
        repetir = input("¿Desea realizar otro cálculo? (s/n): ").lower()
        limpiar_consola()
        if repetir != 's':
            print("Programa finalizado.")
            break

# Ejecutar el programa
if __name__ == "__main__":
    menu_principal()
