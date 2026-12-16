"""
Módulo de carrito de compras - Tech Store
Carrito en memoria por sesión, usando Decimal para cálculos monetarios.
"""

from decimal import Decimal, InvalidOperation
from frontend.catalogo import obtener_producto_por_id


def _validar_id(producto_id):
    """Valida que el ID sea un entero positivo (no booleano)."""
    if isinstance(producto_id, bool):
        return False
    if not isinstance(producto_id, int):
        return False
    return producto_id > 0


def _validar_cantidad(cantidad):
    """Valida que la cantidad sea un entero positivo (no booleano)."""
    if isinstance(cantidad, bool):
        return False
    if not isinstance(cantidad, int):
        return False
    return cantidad > 0


def _validar_precio(precio):
    """Valida que el precio sea numérico, finito y no negativo."""
    try:
        valor = Decimal(str(precio))
        return valor.is_finite() and valor >= 0
    except (InvalidOperation, ValueError, TypeError):
        return False


def crear_carrito():
    """Crea un nuevo carrito vacío para una sesión."""
    return {
        "items": {},  # {producto_id: cantidad}
    }


def agregar_al_carrito(carrito, producto_id, cantidad=1):
    """
    Agrega un producto al carrito.
    Retorna (exito: bool, mensaje: str, carrito_actualizado: dict).
    """
    if not _validar_id(producto_id):
        return False, "ID de producto inválido", carrito

    if not _validar_cantidad(cantidad):
        return False, "Cantidad inválida", carrito

    producto = obtener_producto_por_id(producto_id)
    if producto is None:
        return False, "Producto no encontrado", carrito

    if not _validar_precio(producto["precio"]):
        return False, "Precio inválido", carrito

    carrito["items"][producto_id] = carrito["items"].get(producto_id, 0) + cantidad
    return True, "Producto agregado", carrito


def eliminar_del_carrito(carrito, producto_id):
    """
    Elimina completamente un producto del carrito.
    Retorna (exito: bool, mensaje: str, carrito_actualizado: dict).
    """
    if not _validar_id(producto_id):
        return False, "ID de producto inválido", carrito

    if producto_id not in carrito["items"]:
        return False, "Producto no está en el carrito", carrito

    del carrito["items"][producto_id]
    return True, "Producto eliminado", carrito


def actualizar_cantidad(carrito, producto_id, cantidad):
    """
    Actualiza la cantidad de un producto ya presente en el carrito.
    La cantidad debe ser un entero positivo; para quitar un artículo
    debe usarse eliminar_del_carrito().
    Retorna (exito: bool, mensaje: str, carrito_actualizado: dict).
    """
    if not _validar_id(producto_id):
        return False, "ID de producto inválido", carrito

    if producto_id not in carrito["items"]:
        return False, "Producto no está en el carrito", carrito

    if not _validar_cantidad(cantidad):
        return False, "Cantidad inválida", carrito

    carrito["items"][producto_id] = cantidad
    return True, "Cantidad actualizada", carrito


def aumentar_cantidad(carrito, producto_id):
    """Aumenta en una unidad la cantidad de un producto del carrito."""
    if not _validar_id(producto_id):
        return False, "ID de producto inválido", carrito

    if producto_id not in carrito["items"]:
        return False, "Producto no está en el carrito", carrito

    carrito["items"][producto_id] += 1
    return True, "Cantidad aumentada", carrito


def disminuir_cantidad(carrito, producto_id):
    """Disminuye en una unidad la cantidad, sin bajar nunca de 1."""
    if not _validar_id(producto_id):
        return False, "ID de producto inválido", carrito

    if producto_id not in carrito["items"]:
        return False, "Producto no está en el carrito", carrito

    if carrito["items"][producto_id] <= 1:
        return False, "La cantidad mínima es 1", carrito

    carrito["items"][producto_id] -= 1
    return True, "Cantidad disminuida", carrito


def obtener_items_carrito(carrito):
    """
    Retorna la lista de items del carrito con detalles completos.
    Cada item: {id, nombre, precio, cantidad, subtotal, imagen}
    """
    items = []
    for producto_id, cantidad in carrito["items"].items():
        producto = obtener_producto_por_id(producto_id)
        if producto is None:
            continue

        if not _validar_precio(producto["precio"]):
            continue

        precio = Decimal(str(producto["precio"]))
        subtotal = precio * Decimal(str(cantidad))

        items.append({
            "id": producto_id,
            "nombre": producto["nombre"],
            "precio": precio,
            "cantidad": cantidad,
            "subtotal": subtotal,
            "imagen": producto["imagen"],
        })
    return items


def obtener_total_carrito(carrito):
    """Calcula el total del carrito usando Decimal."""
    items = obtener_items_carrito(carrito)
    total = sum((item["subtotal"] for item in items), Decimal("0.00"))
    return total


def obtener_contador_carrito(carrito):
    """Retorna el total de unidades en el carrito."""
    return sum(carrito["items"].values())


def esta_vacio(carrito):
    """Verifica si el carrito está vacío."""
    return len(carrito["items"]) == 0


def limpiar_carrito(carrito):
    """Vacía completamente el carrito."""
    carrito["items"].clear()
    return True, "Carrito vaciado", carrito


def formatear_precio(valor):
    """Formatea un Decimal como string con 2 decimales."""
    if isinstance(valor, Decimal):
        return f"${valor:,.2f}"
    try:
        return f"${Decimal(str(valor)):,.2f}"
    except (InvalidOperation, ValueError, TypeError):
        return "$0.00"