from collections import deque

# 1. Puntajes por ronda
puntajes = [120, 95, 110, 130]
mayor = puntajes[0]

for i in range(1, len(puntajes)):
    if puntajes[i] > mayor:
        mayor = puntajes[i]

# 2. Lista dinámica de jugadores
jugadores = ["Leo", "Sara", "Mia"]
nuevo_jugador = input("Ingrese nuevo jugador: ")
jugadores.append(nuevo_jugador)

# 3. Cola de turnos
cola_turnos = deque(["Leo", "Sara", "Mia", nuevo_jugador])
turno_actual = cola_turnos.popleft()

# 4. Pila de acciones
historial = []
historial.append("mover")
historial.append("saltar")
historial.append("recoger objeto")
ultima_accion = historial.pop()

# 5. Lista enlazada simulada de niveles
niveles = [
    {"dato": "Nivel 1", "sig": 1},
    {"dato": "Nivel 2", "sig": 2},
    {"dato": "Nivel 3", "sig": -1}
]

print("\n--- REPORTE DEL JUEGO ---")
print("Puntajes:", puntajes)
print("Mayor puntaje:", mayor)
print("Jugadores:", jugadores)
print("Turno actual:", turno_actual)
print("Última acción deshecha:", ultima_accion)
print("Turnos pendientes:", list(cola_turnos))

print("\nRecorrido de niveles:")
actual = 0
while actual != -1:
    print(niveles[actual]["dato"])
    actual = niveles[actual]["sig"]