import os
import sys

# ==========================================
# GESTIÓN DE CONFIGURACIÓN
# ==========================================

# Detectar si el programa se está ejecutando como un .exe compilado o como un script .py
if getattr(sys, 'frozen', False):
    # Si es un .exe, usa la ruta donde está ubicado el ejecutable
    path_script = os.path.dirname(sys.executable)
else:
    # Si es un script .py normal, usa la ruta del script
    path_script = os.path.dirname(os.path.abspath(__file__))

FILE_PATH_CONF = os.path.join(path_script, 'conf.txt')

DEFAULT_CONFIG = {
    "rutas_notas": [os.path.expandvars(r"%USERPROFILE%\Desktop\nota1.txt")],
    "alto_max_pct": 90,
    "ancho_max_pct": 15,
    "margen_top_pct": 0,
    "margen_right_pct": 0,
    "font_size": 12,
    "font_family": "calibri",
    "transparencia_pct": 85,
    "color_fondo": "#000000",
    "color_texto": "#ffffff"
}

# Texto EXACTO para crear el archivo (con una ruta por defecto)
TEXTO_CONF_DEFAULT = """######### Configuracion Del la ventana #########
1:ruta de los archivos
%USERPROFILE%\\Desktop\\nota1.txt
%USERPROFILE%\\Desktop\\nota2.txt
2:tamaño Ventana Vertical maximo(%)
90
3:tamaño Ventana Horizontal maximo (%)
15
4:margen superior (%)
0
5:margen derecho (%)
0
6:tamaño de letra
12
7:tipo de letra
calibri
8:Transparecia (%)
85
9:Color de Fondo (Hexadecimal)
#000000
10:color de Texto (Hexadecimal)
#ffffff"""


def obtener_configuracion():
    if not os.path.exists(FILE_PATH_CONF):
        try:
            print("Creando conf.txt por defecto...")
            with open(FILE_PATH_CONF, 'w', encoding='utf-8') as f:
                f.write(TEXTO_CONF_DEFAULT)
        except Exception as e:
            print(f"Error creando conf.txt: {e}")
            return DEFAULT_CONFIG.copy()

    config_actual = DEFAULT_CONFIG.copy()
    try:
        with open(FILE_PATH_CONF, 'r', encoding='utf-8') as f:
            lineas = [l.strip() for l in f.readlines() if l.strip()]

        # Buscar dónde empiezan las configuraciones numéricas
        indice_fin_rutas = 0
        for i, linea in enumerate(lineas):
            if linea.startswith("2:tamaño"):
                indice_fin_rutas = i
                break

        # 1. Extraer TODAS las rutas que estén entre la línea 1 y la 2
        rutas_procesadas = []
        for i in range(2, indice_fin_rutas):
            ruta = os.path.expanduser(os.path.expandvars(lineas[i]))
            rutas_procesadas.append(ruta)

        if rutas_procesadas:
            config_actual["rutas_notas"] = rutas_procesadas

        # 2. Extraer el resto de configuraciones usando el índice relativo
        idx = indice_fin_rutas
        config_actual["alto_max_pct"] = int(lineas[idx + 1])
        config_actual["ancho_max_pct"] = int(lineas[idx + 3])
        config_actual["margen_top_pct"] = int(lineas[idx + 5])
        config_actual["margen_right_pct"] = int(lineas[idx + 7])
        config_actual["font_size"] = int(lineas[idx + 9])
        config_actual["font_family"] = lineas[idx + 11]
        config_actual["transparencia_pct"] = int(lineas[idx + 13])
        config_actual["color_fondo"] = lineas[idx + 15]
        config_actual["color_texto"] = lineas[idx + 17]

    except Exception as e:
        print(f"Error leyendo configuración: {e}")

    return config_actual