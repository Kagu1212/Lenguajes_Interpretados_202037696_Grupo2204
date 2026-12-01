# ESCENARIO 1: Control de temperatura en autoclave de alimentos
# Sensor MAX31855

sistema_activo = True
temperatura = float(input("Ingrese la temperatura inicial del autoclave en °C: "))
MAX_CICLOS = 10
ciclo = 0

# Restricciones del MAX31855 según el datasheet
RESOLUCION_SENSOR = 0.25       # °C
TIEMPO_CONVERSION_MS = 100     # ms máximo
TIEMPO_INICIO_MS = 200         # ms después del encendido

while sistema_activo and ciclo < MAX_CICLOS:

    print(f"\nCiclo de muestreo: {ciclo + 1}")
    print(f"Temperatura actual: {temperatura} °C")

    # Prioridad 1: condición crítica de seguridad
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    # Prioridad 2: temperatura superior al rango estable
    elif temperatura > 121:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    # Prioridad 3: temperatura inferior al rango estable
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    # Rango estable: 115 °C a 121 °C
    else:
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    ciclo += 1

# Identificación de la causa de finalización
if not sistema_activo:
    print("\nFin de la simulación: se activó la parada de emergencia.")
else:
    print("\nFin de la simulación: se alcanzó el máximo de ciclos.")