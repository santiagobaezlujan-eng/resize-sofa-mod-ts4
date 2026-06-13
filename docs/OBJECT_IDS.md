# Lista de IDs de Objetos - Resize Sofa Mod

Esta es la lista de IDs de objetos compatible con el mod. Úsalos para agregar nuevos sets.

## 🎮 The Sims 4 - Base Game

### Sofás

| Nombre | Tamaño | ID | Precio |
|--------|--------|----|---------|
| Sofá Modern | 1 cuerpo | 36719 | 150 |
| Sofá Modern | 2 cuerpos | 36805 | 180 |
| Sofá Modern | 3 cuerpos | 36813 | 290 |

### Próximos a Documentar

- [ ] Mesas
- [ ] Camas
- [ ] Sillas
- [ ] Otros objetos

---

## 🔍 Cómo Encontrar IDs

### Método 1: Sims 4 Studio

1. Descarga [Sims 4 Studio](https://www.nraas.net/communities/sims4/)
2. Abre tu carpeta de The Sims 4
3. Busca el archivo de objetos
4. Haz clic derecho en el objeto → **View Resource Info**
5. Busca **Instance ID**
6. Cópialo (formato hexadecimal: `0x...` o decimal: `123...`)

### Método 2: S4PE

1. Descarga [S4PE](http://www.modthesims.info/)
2. Abre los archivos de recursos
3. Busca el objeto
4. Copia el Instance ID

### Método 3: En el Juego

1. Abre la consola (`Ctrl + Shift + C`)
2. Escribe: `ts4.object.show_obj_ids()`
3. Selecciona un objeto
4. El ID aparecerá en pantalla

---

## 📝 Formato para Agregar IDs

Si encuentras nuevos objetos compatibles, sigue este formato:

```markdown
### [Nombre del Objeto]

| Nombre | Tamaño | ID | Precio |
|--------|--------|----|---------|
| [Objeto] | [Tamaño] | [ID] | [Precio] |
| [Objeto] | [Tamaño] | [ID] | [Precio] |
| [Objeto] | [Tamaño] | [ID] | [Precio] |
```

Luego crea un Pull Request para actualizar la lista.

---

## ⚠️ Notas Importantes

- Los IDs pueden cambiar entre versiones del juego
- Usa IDs en **decimal**, no hexadecimales
- Verifica el precio en el juego antes de agregarlo
- Si un objeto no está listado, búscalo en [ModTheSims](https://modthesims.info/)

---

## 🤝 Contribuir

¿Encontraste nuevos objetos? ¡Ayuda a actualizar esta lista!

1. Fork el repositorio
2. Edita este archivo
3. Agrega los IDs que encontraste
4. Abre un Pull Request

---

**Última actualización:** 2024
