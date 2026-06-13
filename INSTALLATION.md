# Guía de Instalación - Resize Sofa Mod

## 📋 Requisitos

- **The Sims 4** (versión actual)
- **Python 3.7** (para compilar scripts, opcional si usas versiones pre-compiladas)
- Carpeta `Mods` accesible

## 🔧 Instalación Paso a Paso

### 1. Descarga el Mod

Clona el repositorio o descarga el ZIP:

```bash
git clone https://github.com/santiagobaezlujan-eng/resize-sofa-mod-ts4.git
cd resize-sofa-mod-ts4
```

### 2. Compilar Scripts (Opcional)

Si quieres compilar los scripts Python a `.pyc`:

```bash
python3 -m compileall src/
```

Esto generará archivos `.pyc` en una carpeta `__pycache__`.

### 3. Crear el Paquete `.ts4script`

Los archivos deben empaquetarse en un contenedor `.ts4script`:

**Opción A: Usando Sims 4 Studio**
1. Abre Sims 4 Studio
2. File → New → Script Mod
3. Arrastra los archivos de `src/` al proyecto
4. Guarda como `ResizeSofaMod.ts4script`

**Opción B: Manual (compresión ZIP)**
1. Copia todos los archivos de `src/`
2. Crea un ZIP con los archivos
3. Renómbralo a `ResizeSofaMod.ts4script`

### 4. Crear el Paquete `.package` (UI)

Los recursos UI se guardan en un `.package`:

**Usando Sims 4 Studio**
1. Abre Sims 4 Studio
2. File → New → Package
3. Importa `src/ui/slider_dialog.xml`
4. Guarda como `ResizeSofaUI.package`

### 5. Instalar en la Carpeta Mods

Copia ambos archivos a tu carpeta `Mods` de The Sims 4:

**Windows:**
```
C:\Users\[TuUsuario]\AppData\Local\Packages\TheSims4\LocalCache\Mods\
```

**Mac:**
```
~/Library/Application Support/The Sims 4/Mods/
```

**Estructura final:**
```
Mods/
├── ResizeSofaMod.ts4script
└── ResizeSofaUI.package
```

### 6. Habilitar Mods en el Juego

1. Abre The Sims 4
2. Ve a **Opciones**
3. Selecciona **Otra** → **Mods**
4. Asegúrate de que **"Script Mods"** está habilitado
5. Marca **"Habilitar mods"** (si no está marcado)

### 7. ¡Listo!

Reinicia el juego. Ahora puedes:
1. Hacer clic en un sofá
2. Buscar la opción **"Cambiar tamaño del sofá"**
3. Usa el slider para elegir el tamaño

---

## ⚠️ Solución de Problemas

### El mod no aparece en el juego

**Causa probable:** Los archivos no están en la carpeta correcta o el juego no detecta mods.

**Solución:**
1. Verifica que `Mods` tiene los archivos `.ts4script` y `.package`
2. En Opciones → Otra → Mods, marca **"Habilitar mods"**
3. Reinicia completamente el juego (ciérralo y vuelve a abrirlo)

### La interacción no aparece al hacer clic en el sofá

**Causa probable:** El XML de interacción no está cargado correctamente.

**Solución:**
1. Verifica que el archivo `resize_interaction.xml` está en `src/tuning/`
2. Reconstruye el `.ts4script`
3. Borra la carpeta `localthumbcache.package` en Mods
4. Reinicia el juego

### Error de IDs de objeto

**Causa probable:** Los IDs de sofá no coinciden con tu versión del juego.

**Solución:**
1. Ve a [OBJECT_IDS.md](./docs/OBJECT_IDS.md)
2. Busca los IDs correctos para tu versión
3. Actualiza `src/object_sets/base_game.py`

### El slider no abre

**Causa probable:** El archivo UI no está en el `.package` correcto.

**Solución:**
1. Recrea el `.package` con Sims 4 Studio
2. Asegúrate de que contiene `slider_dialog.xml`
3. Reinicia el juego

---

## 📞 ¿Necesitas Ayuda?

Abre un **Issue** en el repositorio de GitHub con:
- Tu versión de The Sims 4
- Los archivos de log (si tienes)
- Una descripción del problema

---

**¡Disfruta tu mod!** 🎮
