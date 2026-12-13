"""Práctica D2 · Juego de adivinar el número.

from random import randint

MINIMO = 1
MAXIMO = 100
MAX_INTENTOS = 10


def pedir_numero(mensaje):
    """Pide un entero entre MINIMO y MAXIMO hasta que el dato sea válido.

    Una entrada no numérica o fuera de rango NO consume intento.
    """
    while True:
        try:
            numero = int(input(mensaje))
        except ValueError:
            print("Eso no es un número entero. Inténtalo de nuevo.")
            continue
        if MINIMO <= numero <= MAXIMO:
            return numero
        print(f"El número debe estar entre {MINIMO} y {MAXIMO}.")


def jugar_partida(secreto=None):
    """Juega una partida completa.

    Parámetro 'secreto': número a adivinar (si es None se genera al azar;
    permite probar la función con un valor conocido).
    Devuelve una tupla (ganada, intentos_usados).
    """
    if secreto is None:
        secreto = randint(MINIMO, MAXIMO)

    intentos = 0                                   # contador
    while intentos < MAX_INTENTOS:
        intento = pedir_numero(f"Intento {intentos + 1}/{MAX_INTENTOS}: ")
        intentos += 1
        if intento == secreto:
            print(f"¡Acertaste en {intentos} intentos!")
            return True, intentos
        elif intento < secreto:
            print("El número buscado es MAYOR.")
        else:
            print("El número buscado es MENOR.")

    print(f"Has agotado los {MAX_INTENTOS} intentos. Era el {secreto}.")
    return False, intentos


def preguntar_otra_partida():
    """Pregunta si se quiere jugar otra vez; devuelve True o False."""
    while True:
        respuesta = input("¿Jugar otra vez? (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        if respuesta == "n":
            return False
        print("Responde 's' o 'n'.")


def main():
    """Bucle principal: partidas hasta que el usuario no quiera más."""
    jugadas = 0
    ganadas = 0
    print(f"Adivina el número entre {MINIMO} y {MAXIMO}.")

    seguir = True                                  # interruptor del bucle
    while seguir:
        ganada, _ = jugar_partida()
        jugadas += 1
        if ganada:
            ganadas += 1
        seguir = preguntar_otra_partida()

    print(f"Partidas jugadas: {jugadas} · ganadas: {ganadas}")


if __name__ == "__main__":
    main()