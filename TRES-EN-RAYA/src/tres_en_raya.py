import random

respuesta = "SI"

while respuesta.strip().upper() != "NO":
    try:
        usuario = int(input("Selecciona una opcion: 1=piedra 2=papel 3=tijera\n"))
    except ValueError:
        print("Opcion no valida. Intenta de nuevo.")
        continue

    if usuario < 1 or usuario > 3:
        print("Opcion no valida. Intenta de nuevo.")
        continue

    pc = random.randint(1, 3)

    if usuario == pc:
        print("EMPATE")
        respuesta = input("VOLVER A JUGAR? SI/NO\n").strip().upper()
    elif (usuario == 1 and pc == 3) or (usuario == 2 and pc == 1) or (usuario == 3 and pc == 2):
        print("GANASTE")
        respuesta = input("VOLVER A JUGAR? SI/NO\n").strip().upper()
    else:
        print("PERDISTE")
        respuesta = input("VOLVER A JUGAR? SI/NO\n").strip().upper()
