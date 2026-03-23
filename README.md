# 💻 widgetNotav1 — Desktop Notes Tool

Un widget de notas minimalista y funcional para el escritorio de Windows, desarrollado por **VeizagaLabs**. Diseñado para programadores, analistas de ciberseguridad y entusiastas del terminal que necesitan persistencia de datos con una estética técnica "Hacker".

---

## 🚀 Características Principales

* **Interfaz Transparente:** Ajustable mediante configuración para fusionarse con el fondo de pantalla.
* **Sistema de Bloqueo (On/Off):** Evita la edición o el movimiento accidental del widget con un interruptor de seguridad.
* **Recarga en Vivo (Live Reload):** Actualiza el estilo, colores y rutas de notas sin necesidad de reiniciar la aplicación.
* **Multitarea:** Capacidad para manejar múltiples notas simultáneamente en columnas.
* **Privacidad (OPSEC):** Configurado para no subir nunca tus archivos de notas personales o configuraciones locales a la red.

## 🛠️ Requisitos e Instalación

### Requisitos:
* **Sistema Operativo:** Windows 10 / 11.
* **Python:** Versión 3.8 o superior.

### Instalación:
1.  Clona el repositorio en tu máquina:
    ```bash
    git clone [https://github.com/VeizagaLabs/widgetNotav1.git](https://github.com/VeizagaLabs/widgetNotav1.git)
    cd widgetNotav1
    ```
2.  Inicia la aplicación:
    ```bash
    python notasv1.py
    ```

> **Nota:** La primera vez que lo ejecutes, el programa generará automáticamente un archivo `conf.txt` con la configuración por defecto.

## 🎛️ Guía de Configuración (`conf.txt`)

Puedes personalizar el widget editando el archivo `conf.txt` (o haciendo clic en el icono `⚙` en la interfaz).

| Parámetro | Descripción |
| :--- | :--- |
| **Rutas** | Puedes añadir múltiples rutas de archivos `.txt` (soporta `%USERPROFILE%`). |
| **Apariencia** | Personaliza el `color_fondo`, `color_texto` y el nivel de transparencia. |
| **Geometría** | Controla el ancho máximo, el margen superior y el tamaño de la fuente. |

## 🖱️ Controles de Interfaz

* **Icono `↻`**: Recarga toda la aplicación y aplica cambios de `conf.txt`.
* **Icono `⚙`**: Abre el archivo de configuración rápidamente.
* **Icono `x`**: Cierra el widget de la nota actual.
* **Botón Inferior**: Alterna entre el modo **ENCENDIDO** (Edición permitida) y **APAGADO** (Solo lectura/Bloqueado).

---

## 🛡️ Seguridad del Proyecto
Este repositorio utiliza un archivo `.gitignore` optimizado para:
* Ignorar archivos de configuración locales (`conf.txt`).
* Bloquear la subida de notas personales (`*.txt`).
* Evitar carpetas de caché de editores como `.idea/` o `__pycache__/`.

---
**Desarrollado por:** [VeizagaLabs](https://github.com/VeizagaLabs) 