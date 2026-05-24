import tkinter as tk

# Lista de empleados
empleados = ["Ana", "Luis", "Carlos", "Marta"]


entradas = {}


def calcular_horas():

    frame_empleados.pack_forget()
    frame_boton.pack_forget()

    # Limpiar resultados anteriores
    for widget in frame_resultados.winfo_children():
        widget.destroy()

    # Recorrer empleados
    for nombre in empleados:

        texto = entradas[nombre].get()

        try:
            horas = texto.split(",")

            horas = [float(h) for h in horas]

            total = sum(horas)

            if total > 40:
                estado = "Sobretiempo"
            else:
                estado = "Horario Estándar"

            resultado = f"{nombre} | Total: {total} horas | {estado}"

        except:
            resultado = f"{nombre} | Datos inválidos"

        tk.Label(
            frame_resultados,
            text=resultado,
            font=("Arial", 11)
        ).pack(anchor="w", pady=2)


# VENTANA PRINCIPAL
root = tk.Tk()
root.title("Registro de Horas")
root.geometry("800x800")

# TÍTULO
tk.Label(
    root,
    text="Horas trabajadas por empleado",
    font=("Arial", 16)
).pack(pady=10)

# FRAME PARA EMPLEADOS
frame_empleados = tk.Frame(root)
frame_empleados.pack(pady=10)

frame_boton = tk.Frame(root)
frame_boton.pack()

# Crear nombre y caja para cada empleado
for nombre in empleados:

    tk.Label(
        frame_empleados,
        text=nombre,
        font=("Arial", 12, "bold")
    ).pack(anchor="w")

    tk.Label(
        frame_empleados,
        text="Ingrese horas trabajadas (ej: 8,8,8,8,8)"
    ).pack(anchor="w")

    entrada = tk.Entry(frame_empleados, width=40)
    entrada.pack(pady=5)

    entradas[nombre] = entrada

tk.Button(
    frame_boton,
    text="Calcular",
    command=calcular_horas,
    font=("Arial", 12)
).pack(pady=15)


frame_resultados = tk.Frame(root)
frame_resultados.pack(pady=10)


root.mainloop()