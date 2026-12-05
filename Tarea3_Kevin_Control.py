# Tarea 3 — Escenario 2: MPU6050
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": [0x00, 0x40],
        "sampling_rate": 1000
    }
}

direcciones_validas = list(registro_mpu.keys())
limite_busquedas = 3
contador = 0

print("=== Consulta de Registros — MPU6050 ===")
print(f"Direcciones disponibles: {', '.join(direcciones_validas)}\n")

while contador < limite_busquedas:
    consulta = input("Ingrese dirección hexadecimal (ej: 0x3B) o 'salir': ").strip()
    
    if consulta.lower() == "salir":
        print("Finalizando sesión...")
        break
    
    registro = registro_mpu.get(consulta)
    
    if registro:
        print(f"\n✅ Registro encontrado [{consulta}]:")
        print(f"  Nombre:         {registro.get('register_name')}")
        print(f"  Máscara bits:   {registro.get('bit_mask')}")
        print(f"  Frec. muestreo: {registro.get('sampling_rate')} Hz")
        print("-" * 45 + "\n")
    else:
        print(f"\n⚠️ Dirección '{consulta}' NO encontrada.")
        print(f"Direcciones válidas: {', '.join(direcciones_validas)}\n")
    
    contador += 1

if contador >= limite_busquedas:
    print("🔒 Límite de consultas alcanzado. Sesión cerrada.")