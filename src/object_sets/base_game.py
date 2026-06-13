"""Conjuntos de objetos del juego base para Resize Mod"""

# SOFÁS DEL JUEGO BASE
SOFA_SET = {
    0: {"id": 36719, "price": 150},   # Sofá 1 cuerpo
    1: {"id": 36805, "price": 180},   # Sofá 2 cuerpos
    2: {"id": 36813, "price": 290},   # Sofá 3 cuerpos
}

# Diccionario principal con todos los sets de objetos
OBJECT_SETS = {
    "sofá_base": SOFA_SET,
    # Próximos sets:
    # "mesa_base": MESA_SET,
    # "cama_base": CAMA_SET,
    # "silla_base": SILLA_SET,
}

# Información adicional de los sets (nombres, descripciones, etc.)
SET_INFO = {
    "sofá_base": {
        "name": "Sofá Modern",
        "description": "Sofá moderno con opciones de 1, 2 o 3 cuerpos",
        "category": "Sofás",
        "game_pack": "Base Game",
    },
}
