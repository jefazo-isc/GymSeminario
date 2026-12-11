# Kit Forjador de Tesina UAA (`DO-SEE-IT-05` + APA 7) — espacioGYM

Carpeta autocontenida con todas las herramientas para generar, actualizar y auditar el documento final de tesina en formatos `.docx` y `.pdf` cumpliendo el manual institucional **DO-SEE-IT-05** de la Universidad Autónoma de Aguascalientes (UAA) y citación **APA 7**.

---

## Contenido de la carpeta

- `forjar_tesina_uaa.py`: Motor OOXML multipasada. Construye portada UAA, autorizaciones, preliminares, índices sincronizados (*General*, *Tablas*, *Figuras*), acrónimos, *Resumen*/*Abstract*, capítulos, referencias con sangría francesa y anexos sin numeración.
- `generar_diagramas.py`: Genera los diagramas técnicos con tipografía *Times New Roman*, limpia el escudo oficial UAA sobre blanco puro y optimiza capturas de pantalla para mantener ambos archivos debajo de `20 MB`.
- `verify_docx.py`: Auditor automatizado de márgenes, tipografía única, extensión del *Resumen* (`150–300` palabras), sangría francesa (`1.27 cm`), conciliación `1:1` de citas y referencias, repetición de encabezados en tablas, referencias cruzadas (`Tabla N` / `Figura N`) y paginación continua.
- `tesina_parte1.py`, `tesina_parte2.py`, `tesina_data.py`: Manuscrito estructurado editable en Python (portada, preliminares, capítulos I–VI, referencias APA 7 y anexos).
- `extract_facts.py`: Utilidad auxiliar para extraer texto, tablas o metadatos de cualquier borrador `.docx` previo sin arrastrar estilos rotos.
- `INSTRUCCIONES_AGENTE.md`: Especificación técnica para que cualquier agente de IA edite o extienda la tesina correctamente.
- `CONTEXTO_TESINA.md`: Contexto académico, problemática, hipótesis, arquitectura real y métricas verificadas de *espacioGYM (GROM 21)*.
- `assets/` y `figuras/`: Escudo oficial UAA y capturas/diagramas listos para usarse sin rutas externas.

---

## Requisitos previos

1. **Python 3.11+**
2. **LibreOffice** (para convertir `.docx` → `.pdf` y calcular páginas exactas de los índices).
3. **Poppler (`pdftotext` y `pdfinfo`)**:
   - Debian / Ubuntu / Devuan: `sudo apt install libreoffice poppler-utils`
   - Windows (PowerShell con WinGet o Chocolatey): instalar LibreOffice y `poppler` (o ejecutar desde WSL2).
   - macOS (Homebrew): `brew install --cask libreoffice && brew install poppler`
4. **Fuente Times New Roman** instalada en el sistema (`ttf-mscorefonts-installer` en Linux si falta).

---

## Instalación rápida

```bash
cd kit_forjador_tesina_uaa
python3 -m venv .venv
source .venv/bin/activate        # En Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(Si usas `uv`: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`)*

---

## Uso paso a paso

1. *(Opcional)* Si modificas o agregas capturas en `assets/capturas/`, regenera diagramas y figuras optimizadas:
   ```bash
   python generar_diagramas.py
   ```
2. Edita el contenido o los autores en `tesina_parte1.py` y `tesina_parte2.py`.
3. Genera `.docx` y `.pdf` en `salida/`:
   ```bash
   python forjar_tesina_uaa.py tesina_data.py salida/Tesina_espacioGYM_Final.docx
   ```
4. Audita el cumplimiento estricto de formato y citas:
   ```bash
   python verify_docx.py salida/Tesina_espacioGYM_Final.docx salida/Tesina_espacioGYM_Final.pdf
   ```

> **Si retocas texto directamente en LibreOffice / Microsoft Word:** al terminar tus ediciones manuales, haz clic derecho sobre cada tabla de contenido (*Índice General*, *Índice de Tablas*, *Índice de Figuras*) → **Actualizar índice**, guarda y exporta tu PDF final.

---

## Prompt recomendado para usar con tu agente de IA favorito

Copia y pega este texto al abrir esta carpeta en Claude Code, Codex, Cursor, Antigravity o Gemini CLI:

> Lee completos `README.md` e `INSTRUCCIONES_AGENTE.md`. Quiero adaptar o continuar nuestra tesina UAA (`espacioGYM / GROM 21`) trabajando sobre `tesina_parte1.py` y `tesina_parte2.py`. Respeta todas las reglas de `DO-SEE-IT-05` y APA 7 (tercera persona impersonal, sin negritas en cuerpo corrido, prosa continua en lugar de bloques repetitivos, y conciliación 1:1 de citas y referencias). Después de cada edición ejecuta `python forjar_tesina_uaa.py tesina_data.py salida/Tesina_espacioGYM_Final.docx` y `python verify_docx.py salida/Tesina_espacioGYM_Final.docx salida/Tesina_espacioGYM_Final.pdf` hasta que la auditoría termine en 0 errores.
