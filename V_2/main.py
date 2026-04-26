import re
from datetime import datetime

# --- DECLARACION CONSTANTES ---
VALOR_CITA = 50000  
SERVICIOS = {
    "Limpieza": 80000,
    "Calzas": 60000,
    "Extracción": 90000,
    "Diagnóstico": 40000
}
TIPOS_CLIENTE_VALIDOS = ["Particular", "Eps", "Prepagada"]
PRIORIDADES_VALIDAS = ["Normal", "Urgente"]

# --- ESTRUCTURAS DE DATOS ---
registros = []      # Historial global
cola_atencion = []  # FIFO: Para citas Normales
pila_urgencias = [] # LIFO: Para Urgencias médicas

print("--- SISTEMA DE REGISTRO ODONTOLÓGICO V2.0 (QA APPROVED) ---")

while True:
    # 1. Validación de Cédula 
    cedula = input("\nIngrese Cédula: ").strip()
    if not cedula.isdigit() or len(cedula) < 5:
        print("[-] Error: La cédula debe ser numérica y tener al menos 5 dígitos.")
        continue
    
    if any(r['cedula'] == cedula for r in registros):
        print(f"[-] Error: La cédula {cedula} ya se encuentra registrada.")
        continue

    nombre = input("Ingrese Nombre: ").strip().title()

    # 2. Validación de Teléfono
    while True:
        telefono = input("Ingrese Teléfono (7-10 dígitos): ").strip()
        if re.fullmatch(r"(\d{7,10})", telefono):
            break
        print("[-] Error: Formato de teléfono inválido.")

    # 3. Validación de Tipo de Cliente
    while True:
        tipo_cliente = input(f"Tipo de Cliente ({', '.join(TIPOS_CLIENTE_VALIDOS)}): ").strip().capitalize()
        if tipo_cliente in TIPOS_CLIENTE_VALIDOS:
            break
        print(f"[-] Error: Elija una opción válida: {TIPOS_CLIENTE_VALIDOS}")

    # 4. Validación de Servicio
    print(f"Servicios disponibles: {', '.join(SERVICIOS.keys())}")
    atencion_input = input("Tipo de Atención: ").strip().capitalize()
    if atencion_input not in SERVICIOS:
        print("[-] Error: Servicio no reconocido.")
        continue

    # 5. Validación de Cantidad Positiva
    try:
        if atencion_input in ["Limpieza", "Diagnóstico"]:
            cantidad = 1
        else:
            cantidad = int(input(f"Ingrese cantidad para {atencion_input}: "))
            if cantidad <= 0:
                print("[-] Error: La cantidad debe ser mayor a 0.")
                continue
    except ValueError:
        print("[-] Error: Ingrese un número entero válido.")
        continue

    # 6. Validación de Prioridad
    while True:
        prioridad = input("Prioridad (Normal, Urgente): ").strip().capitalize()
        if prioridad in PRIORIDADES_VALIDAS:
            break
        print("[-] Error: Prioridad no válida. Use 'Normal' o 'Urgente'.")

    # 7. Validación de Fecha
    while True:
        fecha_str = input("Fecha de la cita (DD/MM/AAAA): ").strip()
        try:
            fecha_dt = datetime.strptime(fecha_str, "%d/%m/%Y")
            # Validar que la fecha no sea anterior
            if fecha_dt.date() < datetime.now().date():
                print("[-] Error: No se pueden programar citas en fechas pasadas.")
                continue
            break
        except ValueError:
            print("[-] Error: Formato de fecha incorrecto (Use DD/MM/AAAA).")

    # --- PROCESAMIENTO DE DATOS ---
    pago_final = VALOR_CITA + (SERVICIOS[atencion_input] * cantidad)
    
    nuevo_cliente = {
        "cedula": cedula,
        "nombre": nombre,
        "telefono": telefono,
        "tipo": tipo_cliente,
        "servicio": atencion_input,
        "prioridad": prioridad,
        "fecha": fecha_dt.strftime("%d/%m/%Y"),
        "pago": pago_final
    }
    
    # Almacenamiento histórico
    registros.append(nuevo_cliente)
    
    # Lógica de negocio: Urgencias van a Pila, Normales a Cola
    if prioridad == "Urgente":
        pila_urgencias.append(nuevo_cliente)
        print("[+] Registrado en Pila de Urgencias.")
    else:
        cola_atencion.append(nuevo_cliente)
        print("[+] Registrado en Cola de Atención Normal.")

    # Salida del sistema
    if input("\n¿Desea registrar otro cliente? (s/n): ").lower() != "s":
        break

print("\n--- RESUMEN DE REGISTROS ---")
print(f"Total histórico: {len(registros)}")
print(f"En espera (Cola): {len(cola_atencion)}")
print(f"Urgencias (Pila): {len(pila_urgencias)}")