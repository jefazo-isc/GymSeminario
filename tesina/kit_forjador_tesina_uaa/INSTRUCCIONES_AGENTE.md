# Instrucciones Operativas para Agentes de IA (`DO-SEE-IT-05` + APA 7)

Este documento define las reglas técnicas que cualquier agente de código o redacción debe seguir al modificar archivos dentro de `kit_forjador_tesina_uaa/`.

---

## 1. Arquitectura de archivos

- **NO modifiques las reglas de márgenes, secciones ni fuentes en `forjar_tesina_uaa.py`** salvo requerimiento explícito. El motor ya implementa en XML nativo (OOXML):
  - Hoja Carta (`21.59 × 27.94 cm`) con márgenes exactos: izquierdo `3.5 cm`, superior `3.0 cm`, derecho `2.5 cm` e inferior `2.5 cm`.
  - Tipografía única `Times New Roman` en estilos, párrafos, tablas, pies y notas al pie (`12 pt` justificado a `1.5` en cuerpo; `14/13/12 pt` en títulos; `10 pt` en notas/fuentes; `1.0` sencillo en tablas y pies).
  - Paginación en cuatro secciones OOXML:
    1. *Portada*, *Autorización*, *Agradecimientos* y *Dedicatorias*: sin número de página.
    2. *Índice General*, *Índice de Tablas*, *Índice de Figuras*, *Lista de Acrónimos*, *Resumen* y *Abstract*: numeración arábiga abajo a la derecha iniciando en `1`.
    3. *Introducción*, *Capítulos I–VI* y *Referencias*: numeración arábiga continua sin reinicios.
    4. *Anexos A–D*: sin numeración arábiga.
  - Compilación automática en 2–3 pasadas para poblar con punto fijo los números reales de página en todos los índices.
  - Sangría francesa APA 7 exacta de `1.27 cm` (`720 dxa`) en `Referencias`.

---

## 2. Cómo editar el contenido (`tesina_parte1.py` y `tesina_parte2.py`)

Todo el contenido del documento se estructura como diccionarios y listas de bloques Python.

### Tipos de bloque soportados en `cuerpo` y `anexos`
- `{"type": "h1", "text": "...", "page_break": True}` → Título principal (`Heading 1`, `14 pt`).
- `{"type": "h2", "text": "..."}` → Subtítulo nivel 2 (`Heading 2`, `13 pt`).
- `{"type": "h3", "text": "..."}` → Subtítulo nivel 3 (`Heading 3`, `12 pt`).
- `{"type": "p", "text": "..."}` → Párrafo justificado de cuerpo (`12 pt`, interlineado `1.5`).
- `{"type": "list", "items": [...], "ordered": False}` → Lista limpia con viñetas o numerada.
- `{"type": "eq", "formula": "...", "number": "1"}` → Ecuación centrada con número alineado a la derecha.
- `{"type": "table", "title": "...", "headers": [...], "rows": [[...]], "source": "...", "widths": [...]}` → Tabla APA con cabecera repetida en salto de página. La suma de `widths` se ajusta automáticamente a `15.59 cm`.
- `{"type": "figure", "path": "figuras/archivo.png", "caption": "...", "source": "...", "width_cm": 14.5}` → Figura centrada con pie y fuente.
- `{"type": "code", "title": "...", "code": "...", "source": "..."}` → Listado técnico acotado a `10 pt` con borde izquierdo institucional.
- `{"type": "page_break"}` → Salto explícito de página.

### Marcado ligero permitido dentro de `text`
- `*término*`: cursiva (usar únicamente en anglicismos no asimilados, títulos de obra o énfasis puntual).
- `_{sub}`: subíndice nativo OOXML (p. ej. `t_{0j}`, `C_{1}`), evitando símbolos Unicode desalineados.
- `` `identificador` ``: texto técnico discreto para rutas, comandos o tablas SQL manteniendo *Times New Roman*.
- `[[fn: texto aclaratorio]]`: inserta una nota al pie nativa en `word/footnotes.xml` a `10 pt`.
- **Prohibido usar `**negritas**` dentro de párrafos corridos** (solo permitido en títulos, rótulos de tabla/figura y encabezados de tabla).

---

## 3. Reglas editoriales y académicas obligatorias

1. **Redacción en tercera persona impersonal:** usar formas como *"se implementó"*, *"el sistema valida"*, *"el equipo organizó"*. Evitar primera persona plural o singular (*"nosotros hicimos"*, *"implementé"*).
2. **Tiempos verbales:** presente para marco teórico, descripción estable del sistema y conclusiones; pasado para metodología aplicada, desarrollo por *sprints* y resultados medidos.
3. **Prosa continua y coherente:** redactar párrafos cohesionados en lugar de acumular listas con viñetas o bloques copiados entre borradores.
4. **Extensión de *Resumen* y preliminares:**
   - *Agradecimientos* y *Dedicatorias*: máximo `1` cuartilla cada uno.
   - *Resumen*: estrictamente entre `150` y `300` palabras, con máximo `7` palabras clave.
   - *Abstract*: en su propia página tras el *Resumen*, con máximo `7` *keywords*.
5. **Conciliación APA 7 (`1:1`):**
   - Toda cita `(Apellido, Año)` del texto debe existir exactamente en `referencias` (ordenadas alfabéticamente).
   - Toda entrada en `referencias` debe haberse citado al menos una vez en el cuerpo.
6. **Personalización de autores / título:** editar el diccionario `meta` dentro de `tesina_parte1.py` (incluyendo `autores`, `grado`, `materia`, `tutor` y `lugar_fecha`).
7. **Numeración de Tablas y Figuras:** si agregas o quitas una `table` o `figure`, actualiza en la prosa las menciones (`Tabla N`, `Figura N`) y deja que `verify_docx.py` valide la correspondencia.

---

## 4. Verificación obligatoria tras cada edición

```bash
python forjar_tesina_uaa.py tesina_data.py salida/Tesina_espacioGYM_Final.docx
python verify_docx.py salida/Tesina_espacioGYM_Final.docx salida/Tesina_espacioGYM_Final.pdf
```

No entregues cambios sin ver exactamente:
`AUDITORIA EXITOSA: Tesina_espacioGYM_Final.docx cumple al 100% DO-SEE-IT-05 y APA 7.`
Además verifica que ambos archivos pesen menos de `20 MB`.
