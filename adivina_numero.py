import random

def jugar(numero_random, maximo):
    intentos = 0

    while True:
        try:
            if intentos == 10:
                print("Perdiste 😢: Has llegado a los 10 intentos")
                break 

            numero = int(input("\n Tu intento: "))
            
            if 1 > numero or numero > maximo:
                print("\n Número fuera de rango ❌")
                continue

            intentos += 1

            if numero > numero_random:
                print("\n El número secreto es más bajo 📉")
                print(f"\n Intento {intentos}")
                print("\n" + "-" * 40)
            elif numero < numero_random:
                print("\n El número secreto es más alto 📈")
                print(f"\n Intento {intentos}")
                print("\n" + "-" * 40)
            else:
                print("\n 🏆 ¡Felicitaciones! 🏆")
                print(f"\n El número secreto era {numero_random}")
                print(f"\n Lo acertaste en {intentos} intentos")
                break
   
        except ValueError:
            print("\n Error ❌ : Ingrese un número nuevamente")

while True:
    
    while True:
        try:
            print("\n" + "=" * 40)
            print("🎯 ADIVINA EL NÚMERO 🎯")
            print("=" * 40)

            print("\nSeleccione una dificultad:\n")
            print("1️⃣  Fácil   (1 - 50)")
            print("2️⃣  Normal  (1 - 100)")
            print("3️⃣  Difícil (1 - 500)")
            
            dificultad = int(input("\n👉 Opción: "))
            
            if 3 < dificultad or 1 > dificultad:
                print("\n Opción invalida ❌")
                continue
            else:
                break

        except ValueError:
            print("\n Error ❌ : Ingrese un número nuevamente")
        

    if dificultad == 1:
        maximo = 50
        print("\n1️⃣  Fácil   (1 - 50)")
    elif dificultad == 2:
        maximo = 100
        print("\n2️⃣  Normal  (1 - 100)")
    else:
        maximo = 500
        print("\n3️⃣  Difícil (1 - 500)")

    numero_adivinar = random.randint(1, maximo)
    jugar(numero_adivinar, maximo)

    while True:
        decision = input("\n ¿Desea seguir jugando? (s/n) 🤔 ").lower()
        if decision == "s":
            break
        elif decision == "n":
            print("\n 🎉 ¡El juego ha finalizado, gracias por jugarlo! 🎉")
            print("\n By: ESTEBAN CABRAL 🧑🏽")
            exit()
        else:
            print("\n Opción invalida ❌")
