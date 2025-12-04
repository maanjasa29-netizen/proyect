ANCHO = 800
ALTO = 600

# Colores (Para el título/texto)
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)

# --- 2. Variables de Configuración ---
titulo = "FARM GAME"
mensaje_estado = "Menú Principal"

# Factor de escala (0.6 = 60% del tamaño original)
SCALE_FACTOR = 0.6
SPACE = 20

# Lista de datos: (nombre de la imagen, mensaje de acción)
BUTTON_DATA = [
    ('nuevo', "Iniciando Juego Nuevo..."),
    ('cargar', "Abriendo Menú de Carga..."),
    ('opciones', "Ajustando Opciones..."),
    ('salir', "Saliendo... (Cierra la ventana)")
]

# --- 3. CREACIÓN DE BOTONES (Inicialización Global) ---
# Usamos una variable global para asegurar que los Actores estén disponibles para draw() y on_mouse_down()
temp_actor = Actor(BUTTON_DATA[0][0])
temp_actor.scale = SCALE_FACTOR
BUTTON_HEIGHT = temp_actor.height

total_height = (BUTTON_HEIGHT * len(BUTTON_DATA)) + (SPACE * (len(BUTTON_DATA) - 1))
pos_inicial_y = ALTO // 2 - total_height // 2

botones = []
current_y = pos_inicial_y
for data in BUTTON_DATA:
    imagen_nombre = data[0]

    actor = Actor(imagen_nombre, center=(ANCHO // 2, current_y + BUTTON_HEIGHT // 2))
    actor.scale = SCALE_FACTOR

    botones.append({
        'actor': actor,
        'mensaje': data[1]
    })

    current_y += BUTTON_HEIGHT + SPACE


# --- 4. Función DRAW (Dibujado) ---
def draw():
    # 🚨 CORRECCIÓN CLAVE: Dibujar el fondo al inicio limpia los textos anteriores.
    # Usar .fill() o .blit() al comienzo de draw() siempre limpia la pantalla.
    Actor = backgroun(0,0)

    # 2. Dibuja el título del juego
    screen.draw.text(titulo, center=(ANCHO // 2, 80), fontsize=100, color=NEGRO)

    # 3. Dibuja los botones (Actores)
    for boton_info in botones:
        boton_info['actor'].draw()

    # 4. Dibuja el mensaje de estado
    # He ajustado el color a BLANCO con un borde NEGRO para mejorar la visibilidad
    screen.draw.text(mensaje_estado, center=(ANCHO // 2, ALTO - 50), fontsize=40, color=BLANCO, ocolor=NEGRO, owidth=1)


# --- 5. Función ON_MOUSE_DOWN (Manejo de Clics) ---
def on_mouse_down(pos):
    global mensaje_estado

    for boton_info in botones:
        actor = boton_info['actor']
        if actor.collidepoint(pos):
            mensaje_estado = boton_info['mensaje']
            print(f"Acción: {mensaje_estado}")
            break
