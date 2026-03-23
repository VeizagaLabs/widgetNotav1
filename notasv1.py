import tkinter as tk
import os
import subprocess
import platform
import conf
import block_on

# Variables globales para controlar la recarga en vivo
root_app = None
widgets_activos = []


class WidgetNota:
    def __init__(self, master, ruta_nota, index, config):
        self.master = master
        self.ruta_nota = ruta_nota
        self.index = index
        self.config = config

        self.gestor = block_on.GestorEstado()

        dir_nota = os.path.dirname(self.ruta_nota)
        if dir_nota and not os.path.exists(dir_nota):
            try:
                os.makedirs(dir_nota)
            except:
                pass

        self.ventana = tk.Toplevel(master)
        self.ventana.title(os.path.basename(self.ruta_nota))
        self.ventana.overrideredirect(True)
        self.ventana.configure(bg=self.config["color_fondo"])
        self.ventana.attributes("-alpha", self.config["transparencia_pct"] / 100)

        self.ancho_pantalla = self.ventana.winfo_screenwidth()
        self.alto_pantalla = self.ventana.winfo_screenheight()

        self.ancho_ventana, self.pos_x = self.aplicar_geometria_inicial()

        self.construir_interfaz()

        self.ventana.bind("<FocusOut>", self.on_focus_out)
        self.ventana.lower()

        self.cargar_contenido()

    def aplicar_geometria_inicial(self):
        ancho_ventana = int(self.ancho_pantalla * (self.config["ancho_max_pct"] / 100))
        alto_inicial = 100
        margen_derecho_px = int(self.ancho_pantalla * (self.config["margen_right_pct"] / 100))

        espacio_gap = 5
        desplazamiento_x = (ancho_ventana * self.index) + (espacio_gap * self.index)
        pos_x = self.ancho_pantalla - ancho_ventana - margen_derecho_px - desplazamiento_x

        pos_y = int(self.alto_pantalla * (self.config["margen_top_pct"] / 100))

        self.ventana.geometry(f"{ancho_ventana}x{alto_inicial}+{pos_x}+{pos_y}")
        return ancho_ventana, pos_x

    def construir_interfaz(self):
        self.barra_mover = tk.Frame(self.ventana, bg='#1a1a1a', height=20)
        self.barra_mover.pack(side=tk.TOP, fill=tk.X)

        nombre_archivo_titulo = os.path.basename(self.ruta_nota)
        self.titulo = tk.Label(self.barra_mover, text=nombre_archivo_titulo, bg='#1a1a1a', fg='white',
                               font=("Arial", 10, "bold"))
        self.titulo.pack(side=tk.LEFT, padx=5)

        self.frame_botones = tk.Frame(self.barra_mover, bg='#1a1a1a')
        self.frame_botones.pack(side=tk.RIGHT, padx=5)

        self.btn_update = tk.Label(self.frame_botones, text="↻", bg='#1a1a1a', fg='grey', font=("Arial", 12, "bold"),
                                   cursor="hand2")
        self.btn_update.pack(side=tk.LEFT, padx=5)

        self.btn_conf = tk.Label(self.frame_botones, text="⚙", bg='#1a1a1a', fg='grey', font=("Arial", 12),
                                 cursor="hand2")
        self.btn_conf.pack(side=tk.LEFT, padx=5)

        self.btn_cerrar = tk.Label(self.frame_botones, text="x", bg='#1a1a1a', fg='grey', font=("Arial", 12),
                                   cursor="hand2")
        self.btn_cerrar.pack(side=tk.LEFT, padx=0)

        self.btn_power = tk.Button(self.ventana, text="○ APAGADO (Bloqueado)", bg="#4a0000", fg="white",
                                   font=("Arial", 8, "bold"), bd=0,
                                   activebackground="#b71c1c", activeforeground="white", cursor="hand2")
        self.btn_power.pack(side=tk.BOTTOM, fill=tk.X)

        self.texto = tk.Text(self.ventana, wrap=tk.WORD,
                             bg=self.config["color_fondo"], fg=self.config["color_texto"],
                             insertbackground=self.config["color_texto"], state=tk.DISABLED,
                             border=0, highlightthickness=0,
                             font=(self.config["font_family"], self.config["font_size"]))
        self.texto.pack(expand=True, fill=tk.BOTH, padx=10, pady=5)

        self.btn_power.config(command=self.alternar_estado_click)
        self.barra_mover.bind("<ButtonPress-1>", self.gestor.iniciar_movimiento)
        self.barra_mover.bind("<B1-Motion>", lambda event: self.gestor.mover_ventana(event, self.ventana))
        self.texto.bind('<KeyRelease>', self.guardar_contenido)

        # Ocultar o destruir solo esta ventana
        self.btn_cerrar.bind('<Button-1>', lambda e: self.ventana.destroy())
        self.btn_conf.bind('<Button-1>', self.abrir_configuracion)

        # --- AQUI ESTÁ EL CAMBIO CLAVE ---
        self.btn_update.bind('<Button-1>', lambda e: recargar_todo())

    def ajustar_altura(self, event=None):
        self.ventana.update_idletasks()
        count = self.texto.count("1.0", "end", "displaylines")
        num_lineas = int(count[0]) if count else 1

        altura_base = 65
        altura_linea = int(self.config["font_size"] * 1.5)
        nueva_altura = altura_base + (num_lineas * altura_linea)

        h_min = 100
        h_max = int(self.alto_pantalla * (self.config["alto_max_pct"] / 100))

        if nueva_altura < h_min: nueva_altura = h_min
        if nueva_altura > h_max: nueva_altura = h_max

        self.ventana.geometry(f"{self.ancho_ventana}x{nueva_altura}+{self.pos_x}+{self.ventana.winfo_y()}")

    def guardar_contenido(self, event=None):
        self.ajustar_altura()
        if not self.gestor.esta_encendido: return
        try:
            with open(self.ruta_nota, 'w', encoding='utf-8') as file:
                file.write(self.texto.get(1.0, "end-1c"))
        except Exception as e:
            print(f"Error guardando {os.path.basename(self.ruta_nota)}: {e}")

    def cargar_contenido(self):
        if os.path.exists(self.ruta_nota):
            try:
                with open(self.ruta_nota, 'r', encoding='utf-8') as file:
                    contenido = file.read()
                    self.texto.config(state=tk.NORMAL)
                    self.texto.delete(1.0, tk.END)
                    self.texto.insert(tk.END, contenido)
                    self.ajustar_altura()
                    self.gestor.forzar_apagado_si_necesario(self.texto)
            except Exception as e:
                self.texto.config(state=tk.NORMAL)
                self.texto.insert(tk.END, f"Error: {e}")
                self.ajustar_altura()
        else:
            self.texto.config(state=tk.NORMAL)
            self.texto.delete(1.0, tk.END)
            self.texto.insert(tk.END, f"NUEVO ARCHIVO:\n{self.ruta_nota}")
            self.ajustar_altura()

    def alternar_estado_click(self):
        self.gestor.alternar_estado(self.ventana, self.btn_power, self.texto, self.barra_mover, self.guardar_contenido)

    def abrir_configuracion(self, event=None):
        ruta_conf = conf.FILE_PATH_CONF
        try:
            if platform.system() == 'Windows':
                os.startfile(ruta_conf)
            else:
                subprocess.call(('xdg-open', ruta_conf))
        except Exception as e:
            print(e)

    def on_focus_out(self, event):
        self.ventana.lower()


# ==========================================
# LÓGICA DE RECARGA Y ARRANQUE
# ==========================================

def recargar_todo():
    """Destruye todas las ventanas actuales y las vuelve a crear con la nueva configuración."""
    global widgets_activos, root_app
    print("Recargando la aplicación y aplicando cambios...")

    # 1. Obtener la nueva configuración de conf.txt
    nueva_config = conf.obtener_configuracion()

    # 2. Destruir todas las ventanas visuales que están abiertas
    for widget in widgets_activos:
        try:
            widget.ventana.destroy()
        except:
            pass

    widgets_activos.clear()  # Limpiamos la lista

    # 3. Volver a crear los widgets con la configuración fresca
    for indice, ruta in enumerate(nueva_config["rutas_notas"]):
        nuevo_widget = WidgetNota(root_app, ruta, indice, nueva_config)
        widgets_activos.append(nuevo_widget)


def iniciar_app():
    global root_app, widgets_activos
    config = conf.obtener_configuracion()

    root_app = tk.Tk()
    root_app.withdraw()  # Ocultamos la ventana principal invisible

    for indice, ruta in enumerate(config["rutas_notas"]):
        nuevo_widget = WidgetNota(root_app, ruta, indice, config)
        widgets_activos.append(nuevo_widget)

    root_app.mainloop()


if __name__ == "__main__":
    iniciar_app()