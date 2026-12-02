# ESCENARIO 3: MONITOREO DE NIVEL DE TANQUE
# IVAN SAENZ 
# TAREA 2

def simular_sistema_bombeo(nivel_inicial):
    """Simulacion de lógica de control de nivel para un tanque hidroeléctrico
    bajo las especificaciones técnicas del transductor Microsonic."""
    # Si no se pasa un nivel por parámetro, se solicita por teclado
    if nivel_inicial is None:
        try:
            nivel_inicial = float(input("Ingrese el nivel inicial del tanque (%): "))
        except ValueError:
            print("Entrada inválida. Se usará el nivel predeterminado de 12%.")
            nivel_inicial = 12.0


    monitoreo = True
    nivel = nivel_inicial
    ciclo = 0
    MAX_CICLOS = 15  # Limite de ciclos para evitar bucles infinitos en consola
    print(f"\n=========================================")
    print(f" INICIANDO MONITOREO CON NIVEL: {nivel}%")
    print(f"==============")
    while monitoreo and ciclo < MAX_CICLOS:
        ciclo += 1
        print(f"Ciclo #{ciclo:02d} | Estado de Tanque: {nivel}%")
        # 1. Interrupción prioritaria: Falla crítica del sensor
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor(limite critico alcanzado).")
            monitoreo = False    
        # 2. Límite de subnivel: Activación de bomba de llenado
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5   
        # 3. Zona operativa nominal: Estabilidad del sistema
        elif 15 <= nivel <=85:
            print("Control: Operación hidráulica normal")
            nivel += 2   
        # 4. Límite de sobrenivel: Desactivación de bomba por rebose
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4 
        # Diferenciación clara de causa de finalización
        print("\n-----------------------------------------")
        if not monitoreo:
            print("SIMULACIÓN FINALIZADA: Detención por interrupción de falla del sensor.")
        else:
            print(f"SIMULACIÓN PAUZADA: Alcanzo el límite seguro de {MAX_CICLOS} ciclos de muestreo.")
        
if __name__ == "__main__":
    # Caso de prueba A: Nivel bajo (demuestra llenado y estabilización)
    simular_sistema_bombeo(12)
    # Caso de prueba B: Sensor dañado (demuestra interrupción instantánea)
    simular_sistema_bombeo(100)