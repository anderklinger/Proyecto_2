import tkinter as tk
from tkinter import ttk, messagebox
import re
from datetime import datetime

# --- LÓGICA DE NEGOCIO ---
# Variables para precios y validaciones
VALOR_CITA = 50000 
SERVICIOS = {
    "Limpieza": 80000,
    "Calzas": 60000,
    "Extracción": 90000,
    "Diagnóstico": 40000
}
TIPOS_CLIENTE_VALIDOS = ["Particular", "Eps", "Prepagada"]
PRIORIDADES_VALIDAS = ["Normal", "Urgente"]

# Estructuras de almacenamiento:
registros = []       # Lista de todos los clientes
cola_atencion = []   # Estructura para pacientes con prioridad Normal
pila_urgencias = []  # Estructura para pacientes con prioridad Urgente

# --- FUNCIONES ---

def registrar_paciente():
    """
    Función principal que valida los datos del formulario, calcula el costo,
    almacena la información y gestiona las estructuras de datos (Cola/Pila).
    """
    # Extracción y limpieza de datos 
    cedula = entry_cedula.get().strip()
    nombre = entry_nombre.get().strip().title()
    telefono = entry_tel.get().strip()
    tipo_cliente = combo_tipo.get()
    atencion_input = combo_servicio.get()
    prioridad = combo_prioridad.get()
    fecha_str = entry_fecha.get().strip()

    # 1. Validación de Cédula 
    if not cedula.isdigit() or len(cedula) < 5:
        messagebox.showerror("Error", "La cédula debe ser numérica y tener al menos 5 dígitos.")
        return
    
    if any(r['cedula'] == cedula for r in registros):
        messagebox.showerror("Error", f"La cédula {cedula} ya existe.")
        return

    # 2. Validación de Teléfono
    if not re.fullmatch(r"(\d{7,10})", telefono):
        messagebox.showerror("Error", "Teléfono inválido (7-10 dígitos).")
        return

    # 3. Validación de Cantidad
    try:
        if atencion_input in ["Limpieza", "Diagnóstico"]:
            cantidad = 1  # Estos servicios son de cantidad única por defecto
        else:
            cantidad = int(entry_cantidad.get())
            if cantidad <= 0: raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Ingrese una cantidad válida mayor a 0.")
        return

    # 4. Validación de Fecha
    try:
        fecha_dt = datetime.strptime(fecha_str, "%d/%m/%Y")
        if fecha_dt.date() < datetime.now().date():
            messagebox.showerror("Error", "No se permiten fechas pasadas.")
            return
    except ValueError:
        messagebox.showerror("Error", "Formato de fecha incorrecto (DD/MM/AAAA).")
        return

    # --- PROCESAMIENTO ---
    # Cálculo del total: Valor base de la cita + (Costo servicio * cantidad)
    pago_final = VALOR_CITA + (SERVICIOS[atencion_input] * cantidad)
    
    # Creación del diccionario del paciente
    nuevo_cliente = {
        "cedula": cedula, "nombre": nombre, "telefono": telefono,
        "tipo": tipo_cliente, "servicio": atencion_input,
        "prioridad": prioridad, "fecha": fecha_str, "pago": pago_final
    }
    
    registros.append(nuevo_cliente) # Agregar al historial 
        
    # Clasificación según prioridad (Pila vs Cola)
    
    if prioridad == "Urgente":
        pila_urgencias.append(nuevo_cliente)
        status = "Registrado en Pila de Urgencias"
    else:
        cola_atencion.append(nuevo_cliente)
        status = "Registrado en Cola de Atención Normal"

    # Valor de cobro 
    messagebox.showinfo("Éxito", f"Paciente: {nombre}\nTotal a pagar: ${pago_final:,}\n{status}")
    
    # Limpieza interfaz
    limpiar_campos()
    actualizar_resumen()

def limpiar_campos():
    """Borra el contenido de todos los campos de entrada y resetea la fecha."""
    entry_cedula.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    entry_cantidad.delete(0, tk.END)
    entry_fecha.delete(0, tk.END)
    entry_fecha.insert(0, datetime.now().strftime("%d/%m/%Y"))

def actualizar_resumen():
    """Refresca la etiqueta inferior con los conteos actuales de las estructuras."""
    lbl_resumen.config(text=f"Histórico: {len(registros)} | Cola: {len(cola_atencion)} | Pila: {len(pila_urgencias)}")

# --- INTERFAZ GRÁFICA (Tkinter) ---
root = tk.Tk()
root.title("Sistema Odontológico V2.0")
root.geometry("400x550")

# Contenedor principal con margen
main_frame = ttk.Frame(root, padding="20")
main_frame.pack(fill="both", expand=True)

# Título de la aplicación
ttk.Label(main_frame, text="REGISTRO DE PACIENTES", font=("Arial", 14, "bold")).grid(row=0, columnspan=2, pady=10)

# Generación de etiquetas y posicionamiento de campos 
labels = ["Cédula:", "Nombre:", "Teléfono:", "Tipo Cliente:", "Servicio:", "Cantidad:", "Prioridad:", "Fecha (DD/MM/AAAA):"]
for i, text in enumerate(labels):
    ttk.Label(main_frame, text=text).grid(row=i+1, column=0, sticky="w", pady=5)

# Entrada de datos 
entry_cedula = ttk.Entry(main_frame)
entry_cedula.grid(row=1, column=1, sticky="ew")

entry_nombre = ttk.Entry(main_frame)
entry_nombre.grid(row=2, column=1, sticky="ew")

entry_tel = ttk.Entry(main_frame)
entry_tel.grid(row=3, column=1, sticky="ew")

# Menú desplegable 
combo_tipo = ttk.Combobox(main_frame, values=TIPOS_CLIENTE_VALIDOS, state="readonly")
combo_tipo.current(0)
combo_tipo.grid(row=4, column=1, sticky="ew")

 
combo_servicio = ttk.Combobox(main_frame, values=list(SERVICIOS.keys()), state="readonly")
combo_servicio.current(0)
combo_servicio.grid(row=5, column=1, sticky="ew")

entry_cantidad = ttk.Entry(main_frame)
entry_cantidad.insert(0, "1")
entry_cantidad.grid(row=6, column=1, sticky="ew")

 
combo_prioridad = ttk.Combobox(main_frame, values=PRIORIDADES_VALIDAS, state="readonly")
combo_prioridad.current(0)
combo_prioridad.grid(row=7, column=1, sticky="ew")

# Campo fecha con valor predeterminado
entry_fecha = ttk.Entry(main_frame)
entry_fecha.insert(0, datetime.now().strftime("%d/%m/%Y"))
entry_fecha.grid(row=8, column=1, sticky="ew")

# Botón de acción para registro
btn_registrar = ttk.Button(main_frame, text="Registrar Paciente", command=registrar_paciente)
btn_registrar.grid(row=9, columnspan=2, pady=20)

# Etiqueta de estado/resumen al final de la ventana
lbl_resumen = ttk.Label(main_frame, text="Histórico: 0 | Cola: 0 | Pila: 0", font=("Arial", 9, "italic"))
lbl_resumen.grid(row=10, columnspan=2)

# Ejecución principal de la aplicación
root.mainloop()