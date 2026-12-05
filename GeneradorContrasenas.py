print("Bienvenido al generador de contraseñas")
longitud=int(input("Ingrese la longitud de la contraseña (8 a 16): "  ))
while longitud<8 or longitud>16:
    print("La longitud es incorrecta")
    longitud=int(input("Ingrese la longitud de la contraseña (8 a 16): "  ))
print("Longitud correcta")

mayusculas=0
minusculas=0
numeros=0
simbolos=0

while mayusculas+minusculas+numeros+simbolos==0:
  
    mayusculas=int(input("¿Desea incluir mayúsculas? (1=Sí, 0=No): "))
    while mayusculas !=0 and mayusculas!=1:
        print("Opción incorrecta ")
        mayusculas=int(input("¿Desea incluir mayúsculas? (1=Sí, 0=No): "))

    minusculas=int(input("¿Desea incluir minúsculas? (1=Sí, 0=No): "))
    while minusculas !=0 and minusculas!=1:
        print("Opción incorrecta ")
        minusculas=int(input("¿Desea incluir minúsculas? (1=Sí, 0=No): "))

    numeros=int(input("¿Desea incluir números? (1=Sí, 0=No): "))
    while numeros !=0 and numeros!=1:
        print("Opción incorrecta ")
        numeros=int(input("¿Desea incluir números? (1=Sí, 0=No): "))

    simbolos=int(input("¿Desea incluir símbolos? (1=Sí, 0=No): "))
    while simbolos !=0 and simbolos!=1:
        print("Opción incorrecta ")
        simbolos=int(input("¿Desea incluir símbolos? (1=Sí, 0=No): "))

    if mayusculas+minusculas+numeros+simbolos==0:
        print("Debes seleccionar al menos un tipo de caracter")
    else:
        print("Configuración de la contraseña completada correctamente")
        