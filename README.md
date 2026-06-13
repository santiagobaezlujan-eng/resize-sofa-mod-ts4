# Resize Sofa Mod (The Sims 4)

Mod para The Sims 4 que permite cambiar el tamaño de objetos mediante un slider visual, similar a Paralives.

## 📌 Descripción

Este mod añade la funcionalidad de **cambiar el tamaño de objetos del juego** (sofás, sillones, mesas, camas, etc.) mediante un slider interactivo.

**Ejemplo con sofás:**
- Sofá 1 cuerpo → Sofá 2 cuerpos → Sofá 3 cuerpos

Al cambiar el tamaño:
1. El objeto anterior se **destruye**
2. Se coloca el nuevo objeto en la **misma posición**
3. Los **simoleones se ajustan** según la diferencia de precio
4. **El cambio se persiste** (se guarda al cerrar/abrir el juego)

## 🎯 Características

✅ Slider visual para cambiar tamaños  
✅ Ajuste automático de simoleones  
✅ Persistencia de datos (cambios se guardan)  
✅ Escalable (se pueden agregar más objetos fácilmente)  
✅ Empezar con objetos del juego base  
✅ Estructura preparada para expansiones  

## 📁 Estructura del Proyecto

```
resize-sofa-mod-ts4/
├── README.md                          # Este archivo
├── INSTALLATION.md                    # Guía de instalación
├── src/
│   ├── __init__.py
│   ├── resize_mod.py                  # Script principal
│   ├── object_sets/
│   │   ├── __init__.py
│   │   ├── base_game.py               # Objetos del juego base
│   │   ├── expansions/                # (Futuro: packs de expansiones)
│   │   │   └── __init__.py
│   │   └── stuff_packs/               # (Futuro: packs de objetos)
│   │       └── __init__.py
│   ├── ui/
│   │   ├── __init__.py
│   │   └── slider_dialog.xml          # Diálogo del slider
│   └── tuning/
│       ├── __init__.py
│       └── resize_interaction.xml     # Interacción tuneable
├── config/
│   └── README.md                      # Documentación de config
└── docs/
    ├── DEVELOPMENT.md                 # Guía para desarrolladores
    └── OBJECT_IDS.md                  # Lista de IDs de objetos
```

## 🚀 Instalación Rápida

1. **Descarga el mod** desde las releases
2. **Coloca los archivos** en tu carpeta `Mods` de The Sims 4
3. **Reinicia el juego**
4. **¡Listo!** Haz clic en un sofá y busca la opción "Cambiar tamaño"

Ver [INSTALLATION.md](./INSTALLATION.md) para instrucciones detalladas.

## 📖 Guía de Uso

### Cambiar el tamaño de un sofá

1. Selecciona un sofá en el lote
2. Haz clic derecho → **"Cambiar tamaño del sofá"**
3. Se abrirá un slider con las opciones disponibles
4. Elige el tamaño deseado (1, 2, 3 cuerpos)
5. El sofá se reemplazará automáticamente
6. Los simoleones se ajustarán según la diferencia de precio

## 🛠️ Desarrollo

Si quieres agregar más objetos o modificar el mod:

Ver [DEVELOPMENT.md](./docs/DEVELOPMENT.md)

## 📊 Objetos Soportados (v1.0)

### Juego Base
- ✅ Sofás/Sillones (3 variantes)
- 🔄 Próximo: Mesas, Camas, Sillas

### Expansiones (Próximo)
- 🔜 Seasons
- 🔜 Get Famous
- 🔜 Eco Lifestyle

## 📝 Changelog

### v1.0 (En desarrollo)
- ✨ Sistema base de resize
- ✨ Interacción con slider
- ✨ Sofás del juego base (3 tamaños)
- ✨ Ajuste de simoleones
- ✨ Persistencia de datos

## ❓ FAQ

**P: ¿Se puede usar con otros mods?**  
R: Sí, es compatible con la mayoría de mods. No modifica sistemas base.

**P: ¿Cómo agrego más objetos?**  
R: Ver [DEVELOPMENT.md](./docs/DEVELOPMENT.md)

**P: ¿Funciona con expansiones?**  
R: De momento solo con el juego base. Próximamente se agregarán más packs.

## 🤝 Contribuir

Si quieres ayudar a expandir el mod:
1. Fork el repositorio
2. Crea una rama para tu feature
3. Haz commit de tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo licencia MIT. Ver LICENSE para más detalles.

## 🙏 Créditos

- Inspirado en el sistema de customización de Paralives
- Desarrollado para la comunidad de The Sims 4

---

**¿Preguntas o sugerencias?** Abre un Issue en GitHub.
