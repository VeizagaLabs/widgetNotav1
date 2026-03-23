import tkinter as tk


class GestorEstado:
    def __init__(self):
        self.esta_encendido = False
        self.drag_data = {"x": 0, "y": 0}  # Para guardar posición del mouse al mover

    def alternar_estado(self, ventana, btn_power, texto, barra_mover, funcion_guardar):
        """
        Alterna entre encendido y apagado.
        Recibe los widgets para cambiarles el color/estado y la función para guardar.
        """
        self.esta_encendido = not self.esta_encendido

        if self.esta_encendido:
            # ESTADO: ENCENDIDO (Edición permitida)
            btn_power.config(text="● ENCENDIDO", bg="#006400")  # Verde oscuro
            texto.config(state=tk.NORMAL, fg="white")
            barra_mover.config(cursor="fleur")  # Icono de mover
        else:
            # ESTADO: APAGADO (Bloqueado)
            btn_power.config(text="○ APAGADO", bg="#4a0000")  # Rojo oscuro
            texto.config(state=tk.DISABLED)
            barra_mover.config(cursor="arrow")  # Icono normal

            # Al apagar, ejecutamos la función de guardar que nos pasen desde main
            if funcion_guardar:
                funcion_guardar()

    def forzar_apagado_si_necesario(self, texto):
        """Asegura que el texto esté bloqueado si el estado es apagado (útil al iniciar)"""
        if not self.esta_encendido:
            texto.config(state=tk.DISABLED)

    # --- LÓGICA DE MOVIMIENTO DE VENTANA ---
    def iniciar_movimiento(self, event):
        if not self.esta_encendido: return
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y

    def mover_ventana(self, event, ventana):
        if not self.esta_encendido: return
        deltax = event.x - self.drag_data["x"]
        deltay = event.y - self.drag_data["y"]
        x = ventana.winfo_x() + deltax
        y = ventana.winfo_y() + deltay
        ventana.geometry(f"+{x}+{y}")