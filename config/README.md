# Configuración del Mod Resize Sofa

## 📝 Archivos de Configuración

Esta carpeta contiene archivos de configuración para el mod. De momento está vacía, pero en futuras versiones contendrá:

### Planeado (v1.1+)

- **object_sets_custom.json** - Permitir agregar sets personalizados sin modificar código
- **settings.ini** - Opciones globales del mod (precios, mensajes, etc.)
- **pack_definitions.json** - Mapeo de packs para objetos de expansiones

## 🔧 Cómo Funciona Actualmente

Por ahora, todos los sets de objetos se definen en:
```
src/object_sets/base_game.py
```

Si quieres agregar más objetos, edita ese archivo.

## 📋 Estructura de un Set

```python
MI_SET = {
    0: {"id": NUMERO_ID, "price": PRECIO},   # Tamaño pequeño
    1: {"id": NUMERO_ID, "price": PRECIO},   # Tamaño mediano
    2: {"id": NUMERO_ID, "price": PRECIO},   # Tamaño grande
}
```

**Donde:**
- `0, 1, 2` = Índice del tamaño
- `id` = ID único del objeto en The Sims 4
- `price` = Precio en simoleones

## 🔍 Cómo Encontrar IDs de Objetos

1. Usa **Sims 4 Studio** o **S4PE**
2. Abre el archivo de tu juego
3. Busca el objeto que quieres
4. Copia su Instance ID

Ver [docs/OBJECT_IDS.md](../docs/OBJECT_IDS.md) para una lista completa.

## 🚀 Próximas Mejoras

- [ ] Sistema de config JSON
- [ ] Soporte para múltiples tamaños (más de 3)
- [ ] Presets de usuario
- [ ] UI de administrador de sets
