import re  # Importa el módulo para expresiones regulares 
from datetime import datetime  # Importa la clase datetime para manejar y validar fechas

# 1. Definición de varaibles de precios
VALOR_CITA = 50000  
SERVICIOS = {       # Diccionario con los servicios disponibles y sus costos
    "Limpieza": 80000,
    "Calzas": 60000,
    "Extracción": 90000,
    "Diagnóstico": 40000
}

# --- NUEVAS ESTRUCTURAS DINÁMICAS ---
registros = []       # Lista para almacenar todos los clientes
cola_atencion = []   # Lista para simular una COLA (FIFO)
pila_urgencias = []  # Lista para simular una PILA (LIFO)

print("--- REGISTRO DE CLIENTES ODONTOLÓGICOS ---")

# Bucle principal para captura de datos
while True:
    cedula = input("\nIngrese Cédula: ").strip()
    if not cedula.isdigit() or len(cedula) < 5:
        print("Error: Cédula inválida."); continue # Reinicia el ciclo si falla
    
    # Verifica si la cédula ya existe en la lista de registros para evitar duplicados
    if any(r['cedula'] == cedula for r in registros):
        print("Error: Cédula ya registrada."); continue

    
    nombre = input("Ingrese Nombre: ").strip().title()
    telefono = input("Ingrese Teléfono: ").strip()
 
 #Alerta de error: No hay validacion para el campo telefono  
     
    tipos_validos = ["Particular", "Eps", "Prepagada"]
    tipo_cliente = input("Tipo de Cliente (Particular, EPS, Prepagada): ").strip().capitalize()
  
 #Alerta de error: Falta de validacion en tipo cliente
 #Se puede ingresar cualquier valor en el campo y es aceptado 
    
    # Muestra los servicios y valida que con el diccionario
    print(f"Opciones: {', '.join(SERVICIOS.keys())}")
    atencion_input = input("Tipo de Atención: ").strip().capitalize()
    if atencion_input not in SERVICIOS:
        print("Error: Servicio no reconocido."); continue

    try:
        # Si es Limpieza o Diagnóstico, la cantidad se asume como 1 automáticamente
        if atencion_input in ["Limpieza", "Diagnóstico"]:
            cantidad = 1
        else:
            # Para otros servicios, solicita la cantidad (ej. cuántas calzas)
            cantidad = int(input(f"Ingrese cantidad para {atencion_input}: "))
    except ValueError:
        print("Error: Cantidad inválida."); continue


#Alerta de error : La cantidad es entera pero no puede ser negativa

    # Captura de prioridad y fecha 
    prioridad = input("Prioridad (Normal, Urgente): ").strip().capitalize()
    fecha_str = input("Fecha de la cita (DD/MM/AAAA): ").strip()

#Alerta de error: Valdacion de prioridad
#Debe limitarse solo a Normal o urgente, puede recibir otro valor

#Alerta de error: Valdacion de fecha, solo valida el formato
#Debe permitir ingresar fecha actual o posterior. 

  
    try:
        # Intenta convertir el texto de la fecha en un objeto datetime real
        fecha_dt = datetime.strptime(fecha_str, "%d/%m/%Y")
    except ValueError:
        print("Error: Formato de fecha incorrecto."); continue

    # --- CÁLCULO Y ALMACENAMIENTO ---
    # Calcula el costo total: Base + (Costo del servicio * Cantidad)
    pago_final = VALOR_CITA + (SERVICIOS[atencion_input] * cantidad)
    
    # Crea un diccionario con toda la información del cliente
    nuevo_cliente = {
        "cedula": cedula,
        "nombre": nombre,
        "servicio": atencion_input,
        "prioridad": prioridad,
        "fecha": fecha_dt,
        "pago": pago_final
    }
    
    # Agrega al cliente al registro histórico general
    registros.append(nuevo_cliente)
    
    # Agrega al cliente a la cola de atención (orden de llegada para la agenda)
    cola_atencion.append(nuevo_cliente)

    # Pregunta si se desea continuar 
    continuar = input("¿Desea registrar otro cliente? (s/n): ").lower()
    if continuar != "s": break