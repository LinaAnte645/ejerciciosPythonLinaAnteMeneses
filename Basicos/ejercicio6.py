# Una nota dada determine si es aprobada o desaprobada, siempre y cuando la nota sea mayor igual de 3.0 y menor de este valor sera desaprobada
#Ingrese la nota
# si nota es >= 3.0 aprobada
# no, desaprobada
nota = float(input("Ingrese su nota a evaluar: "))
if nota >= 3.0:
    print("Su nota es aprobada, felicitaciones...")
else:
    print("Su nota es desaprobada, por favor esforzarse mas")
