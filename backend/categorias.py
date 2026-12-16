"""Categorías autorizadas y filtrado del catálogo de Tech Store."""

CATEGORIAS_PRINCIPALES = ("Laptops", "PCs", "Componentes", "Monitores", "Audio", "Gaming")
CATEGORIAS_ADICIONALES = ("Periféricos", "Almacenamiento", "Redes", "Accesorios")


def obtener_categorias(solo_principales=False):
    """Devuelve las categorías en el orden en que se muestran en la tienda."""
    if solo_principales:
        return CATEGORIAS_PRINCIPALES
    return CATEGORIAS_PRINCIPALES + CATEGORIAS_ADICIONALES


def filtrar_productos(productos, categoria=None):
    """Devuelve estado, categoría y productos sin modificar el catálogo."""
    if categoria is None or (isinstance(categoria, str) and categoria == "todos"):
        return {"estado": "todos", "categoria": None, "productos": list(productos)}

    if not isinstance(categoria, str) or categoria not in obtener_categorias():
        return {
            "estado": "error",
            "categoria": None,
            "productos": [],
            "mensaje": "La categoría seleccionada no es válida.",
        }

    coincidencias = [producto for producto in productos if producto["categoria"] == categoria]
    return {
        "estado": "ok" if coincidencias else "vacio",
        "categoria": categoria,
        "productos": coincidencias,
    }
