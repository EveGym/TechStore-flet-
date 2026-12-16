"""
Tech Store - Frontend estático (Flet 1.0.5)
Interfaz de tienda web de productos tecnológicos en tema oscuro.
"""

import flet as ft
from frontend.catalogo import obtener_productos_destacados, obtener_todos_los_productos

# =============================================================================
# CONSTANTES DE CONFIGURACIÓN - Personalización manual fácil
# =============================================================================

# --- Colores ---
COLOR_FONDO_PAGINA = "#090E1A"
COLOR_FONDO_ENCABEZADO = "#0D1322"
COLOR_BORDE_ENCABEZADO = "#1E293B"
COLOR_FONDO_TARJETAS = "#131B2E"
COLOR_BORDE_TARJETAS = "#1F2D45"
COLOR_FONDO_SECUNDARIO = "#162033"
COLOR_BORDE_SECUNDARIO = "#26334D"
COLOR_AZUL_PRINCIPAL = "#1D8CF8"
COLOR_AZUL_BRILLANTE = "#2B95FF"
COLOR_TEXTO_PRINCIPAL = "#FFFFFF"
COLOR_TEXTO_SECUNDARIO = "#94A3B8"
COLOR_PRECIO_ANTERIOR = "#64748B"
COLOR_BADGE_FONDO = "#1D8CF8"
COLOR_BADGE_TEXTO = "#FFFFFF"
COLOR_GRADIENTE_INICIO = "#0E172A"
COLOR_GRADIENTE_MEDIO = "#132A52"
COLOR_GRADIENTE_FIN = "#1B1838"
COLOR_BORDE_BANNER = "#1E3A5F"
COLOR_BORDE_PROMO = "#26334D"
COLOR_INDICADOR_ACTIVO = "#2B95FF"
COLOR_INDICADOR_INACTIVO = "#475569"
COLOR_BOTON_SECUNDARIO_BORDE = "#334155"
COLOR_BOTON_PROMO_BORDE = "#475569"

# --- Tipografías y tamaños ---
FUENTE_FAMILIA = "system"
TAMANO_TITULO_HERO = 34
TAMANO_SUBTITULO_HERO = 14
TAMANO_TITULO_SECCION = 21
TAMANO_ENLACE_VER_TODOS = 13
TAMANO_TITULO_PRODUCTO = 14
TAMANO_ESPECIFICACIONES = 12
TAMANO_PRECIO_ACTUAL = 18
TAMANO_PRECIO_ANTERIOR = 12
TAMANO_BOTON_TEXTO = 13
TAMANO_NAVEGACION = 13
TAMANO_CATEGORIA_TITULO = 14
TAMANO_CATEGORIA_SUBTITULO = 12
TAMANO_BENEFICIO_TITULO = 14
TAMANO_BENEFICIO_DESC = 12
TAMANO_BARRA_BUSQUEDA = 14
TAMANO_ENCABEZADO_ACCION = 11

# --- Espaciados y dimensiones ---
ANCHO_MAXIMO_CONTENIDO = 1280
MARGEN_LATERAL = 24
ESPACIADO_SECCIONES = 32
ESPACIADO_COMPONENTES = 16
DURACION_SCROLL_SECCION = 400  # milisegundos
PADDING_TARJETA = 16
PADDING_TARJETA_CATEGORIA = 14
PADDING_BANNER_HERO = 40
PADDING_BANNER_PROMO = 22
PADDING_BENEFICIO = 16
RADIO_BORDE_TARJETA = 12
RADIO_BORDE_BOTON = 8
RADIO_BORDE_BANNER_HERO = 16
RADIO_BORDE_BANNER_PROMO = 14
RADIO_BORDE_BUSQUEDA = 8
RADIO_BORDE_ENCABEZADO_ACCION = 8
ANCHO_AREA_IMAGEN_PRODUCTO = 160
ALTO_AREA_IMAGEN_PRODUCTO = 135
RADIO_BORDE_IMAGEN_PRODUCTO = 8
ALTO_BOTON_PRODUCTO = 38
ALTO_BOTON_CARRITO = 34
ALTO_BARRA_BUSQUEDA = 44
ANCHO_BARRA_BUSQUEDA = 520

# --- Textos ---
# Para modificar el logotipo de la tienda: cambia TEXTO_LOGO o reemplaza el icono en crear_logo()
TEXTO_LOGO = "Tech Store"
# Para modificar la imagen del banner principal: reemplaza el área visual en crear_banner_hero()
# Para modificar las imágenes de los banners secundarios: edita crear_banner_promocional()
TEXTO_BUSCADOR_PLACEHOLDER = "Buscar productos, marcas o categorías..."
TEXTO_CATEGORIAS_BOTON = "Categorías"
NAVEGACION_ITEMS = ["Inicio", "Productos", "Ofertas", "Gaming", "Marcas", "Ayuda"]
HERO_TITULO_LINEA1 = "Tecnología inteligente"
HERO_TITULO_LINEA2 = "para cada espacio"
HERO_SUBTITULO = "Laptops, PCs, componentes, monitores y más, con el rendimiento y la calidad que necesitas."
HERO_BOTON_PRIMARIO = "Ver productos"
HERO_BOTON_SECUNDARIO = "Descubrir ofertas"
SECCION_PRODUCTOS_TITULO = "Productos destacados"
SECCION_PRODUCTOS_VER_TODOS = "Ver todos los productos >"
SECCION_TODOS_TITULO = "Todos los productos"
SECCION_TODOS_VACIO = "No hay productos disponibles por el momento."
# Clave interna para desplazarse a la sección "Todos los productos"
CLAVE_SECCION_TODOS = "todos-los-productos"
PROMO_TITULO_PARTE1 = "Ofertas especiales "
PROMO_TITULO_PARTE2 = "de la semana"
PROMO_SUBTITULO = "Descuentos en laptops, componentes, periféricos y más."
PROMO_BOTON = "Ver ofertas >"
BENEFICIOS = [
    ("Envío rápido", "Recibe tu pedido en 24 a 72 horas.", ft.Icons.LOCAL_SHIPPING_OUTLINED),
    ("Garantía", "Hasta 12 meses en productos seleccionados.", ft.Icons.SHIELD_OUTLINED),
    ("Pago seguro", "Tus compras están protegidas.", ft.Icons.LOCK_OUTLINED),
    ("Soporte especializado", "Te ayudamos antes y después de tu compra.", ft.Icons.SUPPORT_AGENT_OUTLINED),
]

# --- Datos de catálogo ficticio ---
# Los productos ahora se definen en frontend/catalogo.py (CATALOGO_PRODUCTOS)
# Para modificar nombre, categoría, descripción, precio o imagen de un producto:
# edita frontend/catalogo.py y cambia los valores en los diccionarios correspondientes.
# Las imágenes están en assets/images/ y se referencian por ruta relativa (ej: "images/laptop_asus_render.webp")
# Para reemplazar una imagen: sustituye el archivo WebP en assets/images/ y actualiza la ruta en el catálogo.
CATEGORIAS = [
    ("Laptops", ft.Icons.LAPTOP_OUTLINED),
    ("PCs", ft.Icons.DESKTOP_WINDOWS_OUTLINED),
    ("Componentes", ft.Icons.MEMORY_OUTLINED),
    ("Monitores", ft.Icons.MONITOR_OUTLINED),
    ("Audio", ft.Icons.HEADPHONES_OUTLINED),
    ("Gaming", ft.Icons.SPORTS_ESPORTS_OUTLINED),
]


# =============================================================================
# FUNCIONES AUXILIARES PARA ESTILOS REUTILIZABLES
# =============================================================================

def estilo_sombra_tarjeta():
    return ft.BoxShadow(
        spread_radius=0,
        blur_radius=16,
        color=ft.Colors.with_opacity(0.15, ft.Colors.BLACK),
        offset=ft.Offset(0, 4),
    )


def estilo_borde_tarjeta():
    return ft.Border.all(1, COLOR_BORDE_TARJETAS)


def contenedor_tarjeta_base(content, padding=PADDING_TARJETA, width=None, height=None):
    return ft.Container(
        content=content,
        padding=padding,
        bgcolor=COLOR_FONDO_TARJETAS,
        border=estilo_borde_tarjeta(),
        border_radius=RADIO_BORDE_TARJETA,
        width=width,
        height=height,
        shadow=estilo_sombra_tarjeta(),
    )


def texto_blanco(size, weight=None, font_family=FUENTE_FAMILIA):
    return ft.TextStyle(color=COLOR_TEXTO_PRINCIPAL, size=size, weight=weight, font_family=font_family)


def texto_secundario(size, font_family=FUENTE_FAMILIA):
    return ft.TextStyle(color=COLOR_TEXTO_SECUNDARIO, size=size, font_family=font_family)


def texto_azul_brillante(size, weight=None, font_family=FUENTE_FAMILIA):
    return ft.TextStyle(color=COLOR_AZUL_BRILLANTE, size=size, weight=weight, font_family=font_family)


def boton_primario(texto, icono=None, on_click=None, width=None, height=ALTO_BOTON_PRODUCTO):
    contenido = []
    if icono:
        contenido.append(ft.Icon(icono, size=16, color=COLOR_TEXTO_PRINCIPAL))
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_600, color=COLOR_TEXTO_PRINCIPAL))
    else:
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_600, color=COLOR_TEXTO_PRINCIPAL))

    return ft.FilledButton(
        content=ft.Row(contenido, alignment=ft.MainAxisAlignment.CENTER, spacing=8, tight=True),
        on_click=on_click,
        width=width,
        height=height,
        style=ft.ButtonStyle(
            bgcolor=COLOR_AZUL_PRINCIPAL,
            color=COLOR_TEXTO_PRINCIPAL,
            shape=ft.RoundedRectangleBorder(radius=RADIO_BORDE_BOTON),
            padding=ft.Padding.symmetric(horizontal=16, vertical=0),
        ),
    )


def boton_secundario(texto, icono=None, on_click=None, width=None, height=ALTO_BOTON_PRODUCTO):
    contenido = []
    if icono:
        contenido.append(ft.Icon(icono, size=16, color=COLOR_TEXTO_PRINCIPAL))
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL))
    else:
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL))

    return ft.OutlinedButton(
        content=ft.Row(contenido, alignment=ft.MainAxisAlignment.CENTER, spacing=8, tight=True),
        on_click=on_click,
        width=width,
        height=height,
        style=ft.ButtonStyle(
            color=COLOR_TEXTO_PRINCIPAL,
            side=ft.BorderSide(1, COLOR_BOTON_SECUNDARIO_BORDE),
            shape=ft.RoundedRectangleBorder(radius=RADIO_BORDE_BOTON),
            padding=ft.Padding.symmetric(horizontal=16, vertical=0),
            bgcolor=COLOR_FONDO_SECUNDARIO,
        ),
    )


def boton_outline(texto, icono=None, on_click=None, width=None, height=ALTO_BOTON_PRODUCTO):
    contenido = []
    if icono:
        contenido.append(ft.Icon(icono, size=16, color=COLOR_TEXTO_PRINCIPAL))
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL))
    else:
        contenido.append(ft.Text(texto, size=TAMANO_BOTON_TEXTO, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL))

    return ft.OutlinedButton(
        content=ft.Row(contenido, alignment=ft.MainAxisAlignment.CENTER, spacing=8, tight=True),
        on_click=on_click,
        width=width,
        height=height,
        style=ft.ButtonStyle(
            color=COLOR_TEXTO_PRINCIPAL,
            side=ft.BorderSide(1, COLOR_BOTON_PROMO_BORDE),
            shape=ft.RoundedRectangleBorder(radius=RADIO_BORDE_BOTON),
            padding=ft.Padding.symmetric(horizontal=16, vertical=0),
            bgcolor=COLOR_FONDO_SECUNDARIO,
        ),
    )


def badge_pill(texto, color_fondo=COLOR_BADGE_FONDO, color_texto=COLOR_BADGE_TEXTO, size=11):
    return ft.Container(
        content=ft.Text(texto, size=size, weight=ft.FontWeight.W_600, color=color_texto),
        padding=ft.Padding.symmetric(horizontal=8, vertical=2),
        bgcolor=color_fondo,
        border_radius=100,
    )


# =============================================================================
# COMPONENTES DE UI
# =============================================================================

def crear_logo():
    return ft.Row(
        [
            ft.Icon(ft.Icons.SMARTPHONE_OUTLINED, size=28, color=COLOR_AZUL_PRINCIPAL),
            ft.Text(TEXTO_LOGO, size=22, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
        ],
        spacing=8,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )


def crear_boton_categorias():
    return ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.MENU_OUTLINED, size=18, color=COLOR_TEXTO_PRINCIPAL),
                ft.Text(TEXTO_CATEGORIAS_BOTON, size=13, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL),
                ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN_OUTLINED, size=18, color=COLOR_TEXTO_SECUNDARIO),
            ],
            spacing=8,
            tight=True,
        ),
        padding=ft.Padding.symmetric(horizontal=16, vertical=10),
        bgcolor=COLOR_FONDO_SECUNDARIO,
        border=ft.Border.all(1, COLOR_BORDE_SECUNDARIO),
        border_radius=RADIO_BORDE_ENCABEZADO_ACCION,
    )


def crear_barra_busqueda():
    return ft.Container(
        content=ft.Row(
            [
                ft.Icon(ft.Icons.SEARCH_OUTLINED, size=20, color=COLOR_TEXTO_SECUNDARIO),
                ft.TextField(
                    hint_text=TEXTO_BUSCADOR_PLACEHOLDER,
                    hint_style=ft.TextStyle(color=COLOR_TEXTO_SECUNDARIO, size=TAMANO_BARRA_BUSQUEDA),
                    text_style=ft.TextStyle(color=COLOR_TEXTO_PRINCIPAL, size=TAMANO_BARRA_BUSQUEDA),
                    border=ft.InputBorder.NONE,
                    bgcolor=ft.Colors.TRANSPARENT,
                    expand=True,
                    content_padding=ft.Padding.symmetric(horizontal=0, vertical=12),
                ),
                ft.IconButton(
                    icon=ft.Icons.SEARCH_OUTLINED,
                    icon_color=COLOR_TEXTO_PRINCIPAL,
                    icon_size=20,
                    style=ft.ButtonStyle(
                        bgcolor=COLOR_AZUL_PRINCIPAL,
                        shape=ft.RoundedRectangleBorder(radius=RADIO_BORDE_BUSQUEDA),
                        padding=ft.Padding.all(10),
                    ),
                ),
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=ANCHO_BARRA_BUSQUEDA,
        height=ALTO_BARRA_BUSQUEDA,
        padding=ft.Padding.symmetric(horizontal=16, vertical=0),
        bgcolor=COLOR_FONDO_SECUNDARIO,
        border=ft.Border.all(1, COLOR_BORDE_SECUNDARIO),
        border_radius=RADIO_BORDE_BUSQUEDA,
    )


def crear_accion_encabezado(icono, etiqueta, badge_texto=None):
    contenido_icono = ft.Stack(
        [
            ft.Icon(icono, size=22, color=COLOR_TEXTO_PRINCIPAL),
        ],
        width=28,
        height=28,
    )

    if badge_texto:
        contenido_icono.controls.append(
            ft.Container(
                content=ft.Text(badge_texto, size=9, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
                width=16,
                height=16,
                alignment=ft.Alignment.TOP_RIGHT,
                bgcolor=COLOR_AZUL_PRINCIPAL,
                border_radius=8,
                border=ft.Border.all(2, COLOR_FONDO_ENCABEZADO),
            )
        )

    return ft.Column(
        [
            contenido_icono,
            ft.Text(etiqueta, size=TAMANO_ENCABEZADO_ACCION, weight=ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL, text_align=ft.TextAlign.CENTER),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=2,
        tight=True,
    )


def crear_fila_encabezado_superior():
    return ft.Container(
        content=ft.Row(
            [
                # Izquierda: Logo + Categorías
                ft.Row(
                    [crear_logo(), crear_boton_categorias()],
                    spacing=16,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                # Centro: Buscador
                ft.Container(content=crear_barra_busqueda(), alignment=ft.Alignment.CENTER),
                # Derecha: Acciones
                ft.Row(
                    [
                        crear_accion_encabezado(ft.Icons.PERSON_OUTLINED, "Mi cuenta"),
                        crear_accion_encabezado(ft.Icons.FAVORITE_BORDER_OUTLINED, "Favoritos"),
                        crear_accion_encabezado(ft.Icons.SHOPPING_CART_OUTLINED, "Carrito", "0"),
                    ],
                    spacing=24,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=14),
    )


def crear_navegacion_inferior():
    items = []
    for i, item in enumerate(NAVEGACION_ITEMS):
        es_activo = (i == 0)
        tiene_flecha = item in ["Productos", "Marcas", "Ayuda"]
        tiene_badge = (item == "Ofertas")

        contenido = []
        contenido.append(ft.Text(item, size=TAMANO_NAVEGACION, weight=ft.FontWeight.W_600 if es_activo else ft.FontWeight.W_500, color=COLOR_TEXTO_PRINCIPAL if es_activo else COLOR_TEXTO_SECUNDARIO))

        if tiene_flecha:
            contenido.append(ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN_OUTLINED, size=14, color=COLOR_TEXTO_SECUNDARIO))

        if tiene_badge:
            contenido.append(
                ft.Container(
                    content=ft.Text("%", size=9, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
                    padding=ft.Padding.symmetric(horizontal=6, vertical=1),
                    bgcolor=COLOR_AZUL_PRINCIPAL,
                    border_radius=8,
                )
            )

        items.append(
            ft.Container(
                content=ft.Row(contenido, spacing=4, tight=True, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            )
        )

    return ft.Container(
        content=ft.Row(items, alignment=ft.MainAxisAlignment.CENTER, spacing=8),
        padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL, vertical=10),
        border=ft.Border(bottom=ft.BorderSide(1, COLOR_BORDE_ENCABEZADO)),
    )


def crear_encabezado_completo():
    return ft.Container(
        content=ft.Column(
            [
                crear_fila_encabezado_superior(),
                crear_navegacion_inferior(),
            ],
            spacing=0,
        ),
        bgcolor=COLOR_FONDO_ENCABEZADO,
    )


def crear_banner_hero():
    # Columna izquierda
    columna_izquierda = ft.Column(
        [
            ft.Text(HERO_TITULO_LINEA1, size=TAMANO_TITULO_HERO, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
            ft.Text(HERO_TITULO_LINEA2, size=TAMANO_TITULO_HERO, weight=ft.FontWeight.BOLD, color=COLOR_AZUL_BRILLANTE),
            ft.Container(height=12),
            ft.Text(HERO_SUBTITULO, size=TAMANO_SUBTITULO_HERO, color=ft.Colors.with_opacity(0.8, COLOR_TEXTO_PRINCIPAL), width=480),
            ft.Container(height=24),
            ft.Row(
                [
                    boton_primario(HERO_BOTON_PRIMARIO, icono=ft.Icons.ARROW_FORWARD_OUTLINED, width=170),
                    ft.Container(width=16),
                    boton_secundario(HERO_BOTON_SECUNDARIO, icono=ft.Icons.LOCAL_OFFER_OUTLINED, width=180),
                ],
            ),
        ],
        spacing=0,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    # Columna derecha - área visual con iconos de productos
    iconos_productos = [
        ft.Icons.LAPTOP_OUTLINED,
        ft.Icons.DESKTOP_WINDOWS_OUTLINED,
        ft.Icons.MONITOR_OUTLINED,
        ft.Icons.KEYBOARD_OUTLINED,
        ft.Icons.HEADPHONES_OUTLINED,
        ft.Icons.SMARTPHONE_OUTLINED,
    ]

    area_visual = ft.Container(
        content=ft.Stack(
            [
                ft.Container(
                    content=ft.Icon(icono, size=48, color=ft.Colors.with_opacity(0.15, COLOR_TEXTO_PRINCIPAL)),
                    left=pos[0],
                    top=pos[1],
                )
                for pos, icono in zip([
                    (40, 30), (200, 20), (360, 40), (60, 180), (220, 190), (380, 180)
                ], iconos_productos)
            ],
            width=420,
            height=280,
        ),
        width=420,
        height=280,
    )

    # Indicadores de carrusel
    indicadores = ft.Row(
        [
            ft.Container(
                width=10 if i == 0 else 8,
                height=10 if i == 0 else 8,
                bgcolor=COLOR_INDICADOR_ACTIVO if i == 0 else COLOR_INDICADOR_INACTIVO,
                border_radius=5,
            )
            for i in range(3)
        ],
        spacing=6,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [columna_izquierda, area_visual],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(height=20),
                indicadores,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.all(PADDING_BANNER_HERO),
        border_radius=RADIO_BORDE_BANNER_HERO,
        border=ft.Border.all(1, COLOR_BORDE_BANNER),
        gradient=ft.LinearGradient(
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
            colors=[COLOR_GRADIENTE_INICIO, COLOR_GRADIENTE_MEDIO, COLOR_GRADIENTE_FIN],
        ),
        margin=ft.Margin.all(0),
    )


def crear_tarjeta_categoria(nombre, icono):
    return ft.Container(
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(icono, size=28, color=COLOR_AZUL_PRINCIPAL),
                    width=56,
                    height=56,
                    alignment=ft.Alignment.CENTER,
                    bgcolor=ft.Colors.with_opacity(0.1, COLOR_AZUL_PRINCIPAL),
                    border_radius=10,
                ),
                ft.Container(width=12),
                ft.Column(
                    [
                        ft.Text(nombre, size=TAMANO_CATEGORIA_TITULO, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
                        ft.Text("Ver productos >", size=TAMANO_CATEGORIA_SUBTITULO, color=COLOR_TEXTO_SECUNDARIO),
                    ],
                    spacing=2,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.all(PADDING_TARJETA_CATEGORIA),
        bgcolor=COLOR_FONDO_TARJETAS,
        border=estilo_borde_tarjeta(),
        border_radius=RADIO_BORDE_TARJETA,
        shadow=estilo_sombra_tarjeta(),
    )


def crear_tira_categorias():
    tarjetas = [crear_tarjeta_categoria(nombre, icono) for nombre, icono in CATEGORIAS]

    return ft.ResponsiveRow(
        [
            ft.Container(
                content=tarjeta,
                col={"xs": 6, "sm": 4, "md": 3, "lg": 2, "xl": 2},
                padding=ft.Padding.symmetric(horizontal=6, vertical=4),
            )
            for tarjeta in tarjetas
        ],
        columns=12,
        spacing=12,
        run_spacing=12,
    )


def crear_area_imagen_producto(ruta_imagen):
    """Crea el área de imagen del producto usando ft.Image con fallback a icono.

    Para personalizar: cambia la ruta de la imagen en frontend/catalogo.py
    o reemplaza el archivo WebP en assets/images/. El fondo del área usa el
    mismo color que la tarjeta para que la imagen se integre sin recuadro.
    """
    # Icono de respaldo compatible con Flet 1.0.5 para cuando la imagen no cargue
    icono_fallback = ft.Icon(
        ft.Icons.IMAGE_OUTLINED,
        size=64,
        color=ft.Colors.with_opacity(0.2, COLOR_TEXTO_PRINCIPAL),
    )

    area_imagen = ft.Container(
        content=ft.Image(
            src=ruta_imagen,
            width=ANCHO_AREA_IMAGEN_PRODUCTO,
            height=ALTO_AREA_IMAGEN_PRODUCTO,
            fit=ft.BoxFit.CONTAIN,
            error_content=icono_fallback,
        ),
        width=ANCHO_AREA_IMAGEN_PRODUCTO,
        height=ALTO_AREA_IMAGEN_PRODUCTO,
        alignment=ft.Alignment.CENTER,
        bgcolor=COLOR_FONDO_TARJETAS,
        border_radius=RADIO_BORDE_IMAGEN_PRODUCTO,
    )

    return ft.Row([area_imagen], alignment=ft.MainAxisAlignment.CENTER)


def crear_tarjeta_producto(producto):
    # Fila superior: badge + corazón
    fila_superior = ft.Row(
        [
            badge_pill(producto["etiqueta"]) if producto["etiqueta"] else ft.Container(),
            ft.Container(expand=True),
            ft.IconButton(
                icon=ft.Icons.FAVORITE_BORDER_OUTLINED,
                icon_size=20,
                icon_color=COLOR_TEXTO_SECUNDARIO,
                style=ft.ButtonStyle(
                    bgcolor=ft.Colors.with_opacity(0.08, COLOR_TEXTO_PRINCIPAL),
                    shape=ft.RoundedRectangleBorder(radius=100),
                    padding=ft.Padding.all(8),
                ),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.START,
    )

    # Descripción con altura fija para alinear
    descripcion = ft.Container(
        content=ft.Text(
            producto["descripcion"],
            size=TAMANO_ESPECIFICACIONES,
            color=COLOR_TEXTO_SECUNDARIO,
            max_lines=2,
            overflow=ft.TextOverflow.ELLIPSIS,
        ),
        height=40,  # Altura reservada uniforme
        alignment=ft.Alignment.TOP_LEFT,
    )

    # Fila de precio
    controles_precio = [
        ft.Text(f"${producto['precio']:,.2f}", size=TAMANO_PRECIO_ACTUAL, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
    ]

    if producto["precio_anterior"] is not None:
        controles_precio.append(
            ft.Text(
                f"${producto['precio_anterior']:,.2f}",
                size=TAMANO_PRECIO_ANTERIOR,
                color=COLOR_PRECIO_ANTERIOR,
                style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH),
            )
        )

    if producto["descuento"] is not None:
        controles_precio.append(
            ft.Container(width=8),
        )
        controles_precio.append(badge_pill(f"-{producto['descuento']}%"))

    fila_precio = ft.Row(
        controles_precio,
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    # Botón agregar al carrito
    boton_carrito = boton_primario(
        "Agregar al carrito",
        icono=ft.Icons.ADD_SHOPPING_CART_OUTLINED,
        width=float("inf"),
        height=ALTO_BOTON_CARRITO,
    )

    contenido_tarjeta = ft.Column(
        [
            fila_superior,
            ft.Container(height=8),
            crear_area_imagen_producto(producto["imagen"]),
            ft.Container(height=12),
            ft.Text(producto["nombre"], size=TAMANO_TITULO_PRODUCTO, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
            ft.Container(height=6),
            descripcion,
            ft.Container(height=12),
            fila_precio,
            ft.Container(height=12),
            ft.Container(content=boton_carrito, expand=True, alignment=ft.Alignment.BOTTOM_CENTER),
        ],
        spacing=0,
        tight=True,
    )

    return ft.Container(
        content=contenido_tarjeta,
        padding=ft.Padding.all(PADDING_TARJETA),
        bgcolor=COLOR_FONDO_TARJETAS,
        border=estilo_borde_tarjeta(),
        border_radius=RADIO_BORDE_TARJETA,
        shadow=estilo_sombra_tarjeta(),
        width=240,
        height=420,  # Altura fija para uniformidad
    )


def crear_seccion_productos_destacados(ref_columna_principal=None):
    """Muestra los productos destacados y enlaza con el catálogo completo."""
    productos_destacados = obtener_productos_destacados()
    tarjetas_productos = [crear_tarjeta_producto(p) for p in productos_destacados]

    def ir_a_todos_los_productos(e):
        if ref_columna_principal is not None and ref_columna_principal.current is not None:
            e.page.run_task(
                ref_columna_principal.current.scroll_to,
                scroll_key=CLAVE_SECCION_TODOS,
                duration=DURACION_SCROLL_SECCION,
            )

    header = ft.Row(
        [
            ft.Text(SECCION_PRODUCTOS_TITULO, size=TAMANO_TITULO_SECCION, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
            ft.Container(expand=True),
            ft.GestureDetector(
                content=ft.Text(SECCION_PRODUCTOS_VER_TODOS, size=TAMANO_ENLACE_VER_TODOS, weight=ft.FontWeight.W_500, color=COLOR_AZUL_BRILLANTE),
                mouse_cursor=ft.MouseCursor.CLICK,
                on_tap=ir_a_todos_los_productos,
            ),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    grid_productos = ft.Row(
        [ft.Container(content=tarjeta, padding=ft.Padding.symmetric(horizontal=6)) for tarjeta in tarjetas_productos],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
    )

    return ft.Column(
        [
            header,
            ft.Container(height=16),
            ft.Container(content=grid_productos, height=440),
        ],
        spacing=0,
    )


def crear_seccion_todos_los_productos():
    """Muestra el catálogo completo en una cuadrícula adaptable.

    La cuadrícula forma parte del scroll vertical de la página: no tiene
    scroll propio ni una altura fija. Las tarjetas se reutilizan desde
    crear_tarjeta_producto() y el catálogo desde obtener_todos_los_productos().
    """
    productos = obtener_todos_los_productos()

    header = ft.Row(
        [
            ft.Text(SECCION_TODOS_TITULO, size=TAMANO_TITULO_SECCION, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    if not productos:
        contenido = ft.Container(
            content=ft.Text(
                SECCION_TODOS_VACIO,
                size=TAMANO_ESPECIFICACIONES,
                color=COLOR_TEXTO_SECUNDARIO,
            ),
            padding=ft.Padding.all(PADDING_TARJETA),
            alignment=ft.Alignment.CENTER,
            bgcolor=COLOR_FONDO_SECUNDARIO,
            border=estilo_borde_tarjeta(),
            border_radius=RADIO_BORDE_TARJETA,
        )
    else:
        contenido = ft.Row(
            [crear_tarjeta_producto(p) for p in productos],
            wrap=True,
            spacing=ESPACIADO_COMPONENTES,
            run_spacing=ESPACIADO_COMPONENTES,
            alignment=ft.MainAxisAlignment.CENTER,
            run_alignment=ft.MainAxisAlignment.CENTER,
        )

    return ft.Column(
        [
            header,
            ft.Container(height=ESPACIADO_COMPONENTES),
            contenido,
        ],
        key=CLAVE_SECCION_TODOS,
        spacing=0,
    )


def crear_banner_promocional():
    # Iconos de periféricos
    iconos_perifericos = ft.Row(
        [
            ft.Container(
                content=ft.Icon(ft.Icons.KEYBOARD_OUTLINED, size=56, color=ft.Colors.with_opacity(0.3, COLOR_TEXTO_PRINCIPAL)),
                width=100,
                height=100,
                alignment=ft.Alignment.CENTER,
            ),
            ft.Container(width=16),
            ft.Container(
                content=ft.Icon(ft.Icons.MOUSE_OUTLINED, size=56, color=ft.Colors.with_opacity(0.3, COLOR_TEXTO_PRINCIPAL)),
                width=100,
                height=100,
                alignment=ft.Alignment.CENTER,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    columna_izquierda = ft.Column(
        [
            ft.Row(
                [
                    ft.Text(PROMO_TITULO_PARTE1, size=22, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
                    ft.Text(PROMO_TITULO_PARTE2, size=22, weight=ft.FontWeight.BOLD, color=COLOR_AZUL_BRILLANTE),
                ],
                spacing=0,
                tight=True,
            ),
            ft.Container(height=6),
            ft.Text(PROMO_SUBTITULO, size=13, color=ft.Colors.with_opacity(0.8, COLOR_TEXTO_PRINCIPAL)),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )

    return ft.Container(
        content=ft.Row(
            [
                ft.Container(content=columna_izquierda, expand=True),
                ft.Container(content=iconos_perifericos, expand=True),
                ft.Container(
                    content=boton_outline(PROMO_BOTON, width=150),
                    alignment=ft.Alignment.CENTER_RIGHT,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.all(PADDING_BANNER_PROMO),
        border_radius=RADIO_BORDE_BANNER_PROMO,
        border=ft.Border.all(1, COLOR_BORDE_PROMO),
        gradient=ft.LinearGradient(
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
            colors=["#11192E", "#1B1838"],
        ),
    )


def crear_tarjeta_beneficio(titulo, descripcion, icono):
    return ft.Container(
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Icon(icono, size=24, color=COLOR_AZUL_BRILLANTE),
                    width=48,
                    height=48,
                    alignment=ft.Alignment.CENTER,
                    bgcolor=ft.Colors.with_opacity(0.1, COLOR_AZUL_BRILLANTE),
                    border_radius=10,
                ),
                ft.Container(width=14),
                ft.Column(
                    [
                        ft.Text(titulo, size=TAMANO_BENEFICIO_TITULO, weight=ft.FontWeight.BOLD, color=COLOR_TEXTO_PRINCIPAL),
                        ft.Text(descripcion, size=TAMANO_BENEFICIO_DESC, color=COLOR_TEXTO_SECUNDARIO),
                    ],
                    spacing=2,
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding.all(PADDING_BENEFICIO),
        bgcolor=COLOR_FONDO_TARJETAS,
        border=estilo_borde_tarjeta(),
        border_radius=RADIO_BORDE_TARJETA,
        shadow=estilo_sombra_tarjeta(),
    )


def crear_barra_beneficios():
    tarjetas = [crear_tarjeta_beneficio(t, d, i) for t, d, i in BENEFICIOS]

    return ft.ResponsiveRow(
        [
            ft.Container(
                content=tarjeta,
                col={"xs": 6, "sm": 6, "md": 3, "lg": 3, "xl": 3},
                padding=ft.Padding.symmetric(horizontal=6, vertical=4),
            )
            for tarjeta in tarjetas
        ],
        columns=12,
        spacing=12,
        run_spacing=12,
    )


def crear_contenido_principal():
    # Referencia al scroll principal para el enlace "Ver todos los productos".
    ref_columna_principal = ft.Ref[ft.Column]()

    return ft.Container(
        content=ft.Column(
            [
                ft.Container(height=ESPACIADO_SECCIONES),
                crear_banner_hero(),
                ft.Container(height=ESPACIADO_SECCIONES),
                ft.Container(
                    content=crear_tira_categorias(),
                    padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
                ),
                ft.Container(height=ESPACIADO_SECCIONES),
                ft.Container(
                    content=crear_seccion_productos_destacados(ref_columna_principal),
                    padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
                ),
                ft.Container(height=ESPACIADO_SECCIONES),
                ft.Container(
                    content=crear_seccion_todos_los_productos(),
                    padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
                ),
                ft.Container(height=ESPACIADO_SECCIONES),
                ft.Container(
                    content=crear_banner_promocional(),
                    padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
                ),
                ft.Container(height=ESPACIADO_SECCIONES),
                ft.Container(
                    content=crear_barra_beneficios(),
                    padding=ft.Padding.symmetric(horizontal=MARGEN_LATERAL),
                ),
                ft.Container(height=ESPACIADO_SECCIONES * 2),
            ],
            ref=ref_columna_principal,
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
        ),
        alignment=ft.Alignment.TOP_CENTER,
        width=ANCHO_MAXIMO_CONTENIDO,
    )


def crear_vista_principal(page: ft.Page):
    page.bgcolor = COLOR_FONDO_PAGINA
    page.theme_mode = ft.ThemeMode.DARK

    return ft.Column(
        [
            crear_encabezado_completo(),
            ft.Container(
                content=crear_contenido_principal(),
                alignment=ft.Alignment.TOP_CENTER,
                expand=True,
            ),
        ],
        spacing=0,
        expand=True,
    )


# =============================================================================
# FUNCIÓN PRINCIPAL PARA CONEXIÓN DESDE main.py
# =============================================================================

def main(page: ft.Page):
    """Punto de entrada de la vista principal de Tech Store."""
    page.title = "Tech Store"
    page.add(crear_vista_principal(page))


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
