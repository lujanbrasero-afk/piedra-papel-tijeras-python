nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")

while True:
    print("\n--- ¡Nueva Ronda! ---")
    jugador1 = input(f"¡Hola {nombre1}! ¿Qué eliges? ¿Piedra, papel o tijeras?: ").lower().strip()
    jugador2 = input(f"¡Hola {nombre2}! ¿Qué eliges? ¿Piedra, papel o tijeras?: ").lower().strip()
    
    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"
    
    if jugador1 == jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado esta ronda:", nombre1)
    else:
        print("Ha ganado esta ronda:", nombre2)
    
    continuar = input("¿Quieren seguir jugando?: ").lower().strip()
    if continuar == "n" or continuar == "no":
        print("Gracias por jugar! El juego ha terminado")
        break