from collections import deque

# 1. Arreglo de puntajes
puntajes = [78, 85, 91, 67, 88]
suma = 0

for p in puntajes:
    suma += p

promedio = suma / len(puntajes)

# 2. Lista dinámica de participantes
participantes = ["Ana", "Luis", "Marta"]
nuevo = input("Ingrese un nuevo participante: ")
participantes.append(nuevo)

# 3. Cola de turnos
turnos = deque(["T1", "T2", "T3"])
siguiente_turno = turnos.popleft()

# 4. Pila de acciones
acciones = []
acciones.append("calcular promedio")
acciones.append("agregar participante")
acciones.append("atender turno")
accion_deshacer = acciones.pop()

# 5. Lista enlazada simulada
etapas = [
    {"dato": "Registro", "sig": 1},
    {"dato": "Validación", "sig": 2},
    {"dato": "Cierre", "sig": -1}
]

print("\n--- REPORTE GENERAL ---")
print("Puntajes:", puntajes)
print("Promedio:", promedio)
print("Participantes:", participantes)
print("Turno atendido:", siguiente_turno)
print("Acción deshecha:", accion_deshacer)
print("Turnos pendientes:", list(turnos))

print("\nRecorrido de etapas:")
actual = 0
while actual != -1:
    print(etapas[actual]["dato"])
    actual = etapas[actual]["sig"]