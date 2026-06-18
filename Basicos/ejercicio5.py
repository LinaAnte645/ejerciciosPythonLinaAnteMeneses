# Teniendo 2 numeros realice las operaciones suma, resta, multiplicacion y division, segun determine el usuario

numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))
operacion = int(input("Ingrese el numero correspondiente a la operacion a realizar... 1. suma / 2.resta / 3. multiplicacion / 4. division: "))

if operacion == 1:
    suma = numero1 + numero2
    print("La suma total de variable numero1 mas numero2 es: ", suma)
elif operacion == 2:
    resta = numero1 - numero2
    print("La resta total de variable numero1 menos numero2 es: ", resta)
elif operacion == 3:
    multiplicacion = numero1 * numero2
    print("La multiplicacion  de las variable numero1 por  numero2 es: ", multiplicacion)
elif operacion == 4:
    if numero2 != 0:
         division = numero1 / numero2
         print("La division  de la variable numero1 entre  numero2 es: ", division)
    else:
        print("Error, no se puede dividir por 0")
else:
    print("Error")