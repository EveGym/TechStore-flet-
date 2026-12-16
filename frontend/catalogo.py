"""
Catálogo temporal de productos - Tech Store
Modifica esta lista para cambiar nombres, categorías, precios, descripciones e imágenes.
Posteriormente será sustituido por una base de datos SQLite.
"""

CATALOGO_PRODUCTOS = [
    {
        "id": 1,
        "nombre": "Laptop ASUS Vivobook 15",
        "categoria": "Laptops",
        "descripcion": "Intel Core i5 · 16 GB RAM · 512 GB SSD · 15.6\" FHD",
        "precio": 799.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Más vendido",
        "destacado": True,
        "imagen": "images/laptop_asus_render.webp",
    },
    {
        "id": 2,
        "nombre": "PC Gaming Tech Store T1",
        "categoria": "PCs",
        "descripcion": "AMD Ryzen 5 7600 · RTX 4060 · 16 GB RAM · 1 TB SSD",
        "precio": 1249.00,
        "precio_anterior": 1399.00,
        "descuento": 11,
        "etiqueta": "Oferta",
        "destacado": True,
        "imagen": "images/pc_gaming_render.webp",
    },
    {
        "id": 3,
        "nombre": "Tarjeta Gráfica NVIDIA RTX 4060",
        "categoria": "Componentes",
        "descripcion": "8 GB GDDR6 · Ray Tracing · DLSS 3",
        "precio": 329.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/rtx_4060_render.webp",
    },
    {
        "id": 4,
        "nombre": "Monitor LG UltraGear 27\"",
        "categoria": "Monitores",
        "descripcion": "27\" QHD (2560 x 1440) · 165 Hz · 1 ms · IPS",
        "precio": 369.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/monitor_lg_render.webp",
    },
    {
        "id": 5,
        "nombre": "Audífonos Gaming Logitech G Pro X",
        "categoria": "Audio",
        "descripcion": "Sonido 7.1 · Micrófono Blue VO!CE · Conexión USB",
        "precio": 129.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/audifonos_logitech_render.webp",
    },
    {
        "id": 6,
        "nombre": "Laptop Lenovo IdeaPad Gaming 3",
        "categoria": "Laptops",
        "descripcion": "AMD Ryzen 7 5800H · RTX 3050 · 16 GB RAM · 512 GB SSD",
        "precio": 899.00,
        "precio_anterior": 999.00,
        "descuento": 10,
        "etiqueta": "Descuento",
        "destacado": False,
        "imagen": "images/laptop_lenovo_render.webp",
    },
    {
        "id": 7,
        "nombre": "Teclado Mecánico Keychron K2",
        "categoria": "Componentes",
        "descripcion": "Switches Gateron Brown · 75% layout · RGB · Bluetooth 5.1",
        "precio": 89.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/teclado_keychron_render.webp",
    },
    {
        "id": 8,
        "nombre": "Mouse Gaming Razer DeathAdder V3",
        "categoria": "Gaming",
        "descripcion": "Sensor 30K DPI · 8000 Hz · 59 g · Ergonómico diestro",
        "precio": 149.00,
        "precio_anterior": 169.00,
        "descuento": 12,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/mouse_razer_render.webp",
    },
    {
        "id": 9,
        "nombre": "Monitor Samsung Odyssey G5 32\"",
        "categoria": "Monitores",
        "descripcion": "32\" QHD · 165 Hz · 1 ms · Curva 1000R · FreeSync Premium",
        "precio": 429.00,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": False,
        "imagen": "images/monitor_samsung_render.webp",
    },
    {
        "id": 10,
        "nombre": "Altavoces Logitech Z407 Bluetooth",
        "categoria": "Audio",
        "descripcion": "2.1 canales · 80 W · Subwoofer inalámbrico · Control dial",
        "precio": 119.00,
        "precio_anterior": 139.00,
        "descuento": 14,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/altavoces_logitech_render.webp",
    },
]


def obtener_productos_destacados():
    """Retorna solo los productos marcados como destacados."""
    return [p for p in CATALOGO_PRODUCTOS if p["destacado"]]


def obtener_todos_los_productos():
    """Retorna todos los productos del catálogo."""
    return CATALOGO_PRODUCTOS


def obtener_producto_por_id(producto_id):
    """Busca un producto por su ID."""
    for p in CATALOGO_PRODUCTOS:
        if p["id"] == producto_id:
            return p
    return None