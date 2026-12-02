# ==============================================================================
# UNAD - LENGUAJES INTERPRETADOS (CÓDIGO: 202037696_63)
# TAREA 3 - ESCENARIO 3: Flujómetro Ultrasónico TUF-2000M (Protocolo Modbus RTU)
# ==============================================================================

# Mapa de registros Modbus :
# unit, multiplier, modbus_type
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

def consultar_memoria_modbus():
    """
    Realiza consultas dinámicas e interactivas al mapa de memoria del transductor.
    Utiliza el método seguro .get(), finaliza tras una consulta exitosa (break)
    y limita a máximo 5 intentos fallidos para control de iteraciones.
    """
    intentos = 0
    MAX_INTENTOS = 5  # Control numérico para limitar búsquedas infructuosas
    
    print("\n=========================================================")
    print("  SISTEMA DE DIAGNÓSTICO MODBUS - FLUJÓMETRO TUF-2000M  ")
    print("=========================================================")
    print(f"Direcciones mapeadas disponibles: {', '.join(modbus_tuf.keys())}")
    
    while intentos < MAX_INTENTOS:
        intentos += 1
        print(f"\n[Intento #{intentos}/{MAX_INTENTOS}]")
        direccion = input("Ingrese la dirección hexadecimal (ej. 0x01) o 'salir': ").strip().lower()
        
        if direccion == "salir":
            print("Sesión de consulta finalizada por el usuario.")
            break
            
        # Acceso defensivo de primer nivel mediante .get()
        registro_info = modbus_tuf.get(direccion)
        
        if registro_info is not None:
            print(f" -> REGISTRO ENCONTRADO EN DIRECCIÓN {direccion.upper()}:")
            print(f"    • Unidad de Medida  : {registro_info.get('unit')}")
            print(f"    • Factor de Escala : {registro_info.get('multiplier')}")
            print(f"    • Tipo de Registro  : {registro_info.get('modbus_type')}")
            print("\n[✓] Consulta exitosa completada. Cerrando sesión de búsqueda.")
            break  # Finaliza inmediatamente tras una búsqueda exitosa
        else:
            print(f" [!] ERROR DE CONSULTA: La dirección '{direccion}' no existe en la tabla Modbus.")
            if intentos < MAX_INTENTOS:
                print("     Verifique e intente nuevamente.")

    if intentos >= MAX_INTENTOS and registro_info is None:
        print("\n---------------------------------------------------------")
        print("SIMULACIÓN PAUSADA: Se alcanzó el límite seguro de 5 intentos sin éxito.")
        print("---------------------------------------------------------")

if __name__ == "__main__":
    consultar_memoria_modbus()