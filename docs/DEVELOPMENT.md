# Guía de Desarrollo - Resize Sofa Mod

## 🎯 Arquitectura General

```
resize-sofa-mod-ts4/
├── src/
│   ├── resize_mod.py          ← Script principal con lógica
│   ├── object_sets/           ← Definiciones de sets de objetos
│   ├── ui/                    ← Recursos de interfaz
│   └── tuning/                ← Configuraciones de interacciones
└── docs/
    ├── DEVELOPMENT.md         ← Este archivo
    └── OBJECT_IDS.md          ← IDs de objetos
```

## 🔧 Cómo Funciona

### 1. **Registro de la Interacción**
Cuando el jugador hace clic en un objeto compatible, aparece la opción **"Cambiar tamaño"**.

**Archivo:** `src/tuning/resize_interaction.xml`

### 2. **Mostrar el Slider**
Se abre un diálogo con un slider visual.

**Archivo:** `src/ui/slider_dialog.xml`

### 3. **Reemplazar el Objeto**
Cuando el jugador confirma, se ejecuta:

```python
ResizeObjectInteraction.replace_object(
    current_object,
    new_object_id,
    household
)
```

**Archivo:** `src/resize_mod.py`

**Lo que hace:**
1. Guarda posición, rotación y precio del objeto actual
2. Busca el nuevo objeto en `OBJECT_SETS`
3. Destruye el objeto actual
4. Crea el nuevo objeto en la misma posición
5. Ajusta simoleones según la diferencia de precio
6. Persiste los cambios

## 📦 Agregar Nuevos Objetos

### Paso 1: Obtener IDs

Usa **Sims 4 Studio** para encontrar los IDs:
1. File → Open → Tu carpeta de Sims 4
2. Busca el objeto
3. Copia el **Instance ID**

### Paso 2: Crear el Set

Agrega a `src/object_sets/base_game.py`:

```python
# MESAS DEL JUEGO BASE
MESA_SET = {
    0: {"id": 12345, "price": 200},   # Mesa pequeña
    1: {"id": 12346, "price": 300},   # Mesa mediana
    2: {"id": 12347, "price": 400},   # Mesa grande
}

# Actualizar OBJECT_SETS
OBJECT_SETS = {
    "sofá_base": SOFA_SET,
    "mesa_base": MESA_SET,  # ← NUEVO
}
```

### Paso 3: Actualizar Slider

Modifica `src/ui/slider_dialog.xml` si los tamaños son diferentes:

```xml
<SliderOptions>
    <Option value="0">
        <Label>Pequeño</Label>
        <Price>200</Price>
    </Option>
    <!-- ... más opciones ... -->
</SliderOptions>
```

### Paso 4: Actualizar Documentación

Agrega a `docs/OBJECT_IDS.md`:

```markdown
### Mesas (Base Game)
- Mesa Pequeña: 12345 | 200 simoleones
- Mesa Mediana: 12346 | 300 simoleones
- Mesa Grande: 12347 | 400 simoleones
```

## 🧪 Testing

### Prueba Local

1. Copia los archivos a tu carpeta `Mods`
2. Abre The Sims 4
3. Crea un lote de prueba
4. Coloca un sofá
5. Haz clic → "Cambiar tamaño"
6. Verifica que el slider aparece
7. Selecciona un tamaño
8. Comprueba que:
   - El sofá cambió de tamaño
   - Los simoleones se ajustaron
   - El cambio persiste (cierra/abre el juego)

### Checklist de Validación

- [ ] Interacción aparece en objetos compatibles
- [ ] Slider abre correctamente
- [ ] Se puede seleccionar todos los tamaños
- [ ] Objeto se reemplaza en la misma posición
- [ ] Rotación se mantiene
- [ ] Simoleones se ajustan correctamente
- [ ] Cambios persisten
- [ ] No hay errores en la consola

## 🚀 Estructura de Expansiones

Para agregar objetos de expansiones:

```python
# src/object_sets/expansions/seasons.py
SOFA_SEASONS = {
    0: {"id": 99001, "price": 250},
    1: {"id": 99002, "price": 300},
    2: {"id": 99003, "price": 400},
}

# src/object_sets/__init__.py
from .expansions import seasons

OBJECT_SETS_SEASONS = {
    "sofá_seasons": seasons.SOFA_SEASONS,
}
```

## 🐛 Debug

### Ver logs

Abra la consola de Python del juego (`Ctrl + Shift + C`) y escriba:

```
ts4.debug.enable_debug_output()
```

### Mensajes de Debug

En `resize_mod.py` hay prints que aparecen en:

```
C:\Users\[Usuario]\AppData\Local\Packages\TheSims4\LocalState\Sims 4.log
```

Búsca líneas que comienzan con `[ResizeMod]`

## 📚 Referencias

- [The Sims 4 Modding Community](https://modthesims.info/)
- [Sims 4 Studio](https://www.nraas.net/communities/sims4/)
- [S4PE - Editor de Paquetes](http://www.modthesims.info/)

## 💡 Tips de Desarrollo

1. **Usa Version Control:** Commits frecuentes ayudan a rastrear cambios
2. **Documenta IDs:** Mantén `OBJECT_IDS.md` actualizado
3. **Prueba incremental:** Agrega un objeto a la vez
4. **Valida XML:** Asegúrate de que los XMLs sean válidos
5. **Lee los logs:** Los errores suelen estar en `Sims 4.log`

---

¿Preguntas? Abre un Issue en GitHub.
