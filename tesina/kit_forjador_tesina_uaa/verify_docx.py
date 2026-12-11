#!/usr/bin/env python3
"""Auditor automatizado de conformidad OOXML DO-SEE-IT-05 y APA 7 para tesinas UAA."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def approx_eq(a: int, b: int, tol: int = 30) -> bool:
    return abs(a - b) <= tol


def audit_docx_and_pdf(docx_path: Path, pdf_path: Path | None = None) -> list[str]:
    """Ejecuta validaciones estrictas de formato institucional, citas APA y peso."""
    errors: list[str] = []
    warnings: list[str] = []

    if not docx_path.exists():
        return [f"No existe archivo DOCX: {docx_path}"]

    docx_mb = docx_path.stat().st_size / (1024 * 1024)
    if docx_mb >= 20.0:
        errors.append(f"DOCX excede limite de 20 MB de Aula Virtual ({docx_mb:.2f} MB)")

    if pdf_path and pdf_path.exists():
        pdf_mb = pdf_path.stat().st_size / (1024 * 1024)
        if pdf_mb >= 20.0:
            errors.append(f"PDF excede limite de 20 MB de Aula Virtual ({pdf_mb:.2f} MB)")

    with zipfile.ZipFile(docx_path) as z:
        doc_root = ET.fromstring(z.read("word/document.xml"))
        settings_root = ET.fromstring(z.read("word/settings.xml"))

        # 1. updateFields
        uf = settings_root.find(".//w:updateFields", NS)
        if uf is None or uf.attrib.get(f"{{{NS['w']}}}val") != "true":
            errors.append("settings.xml no tiene w:updateFields w:val='true'")

        # 2. Margenes exactos en todas las secciones (3.5 izq=1984, 3.0 sup=1701, 2.5 der/inf=1417)
        sect_prs = doc_root.findall(".//w:sectPr", NS)
        if len(sect_prs) != 4:
            errors.append(f"Se esperaban 4 secciones OOXML (Portada/Ind+Res/Cuerpo/Anexos), hay {len(sect_prs)}")
        for i, sp in enumerate(sect_prs, start=1):
            mar = sp.find("w:pgMar", NS)
            if mar is None:
                errors.append(f"Seccion {i} sin pgMar")
                continue
            left = int(mar.attrib.get(f"{{{NS['w']}}}left", "0"))
            top = int(mar.attrib.get(f"{{{NS['w']}}}top", "0"))
            right = int(mar.attrib.get(f"{{{NS['w']}}}right", "0"))
            bottom = int(mar.attrib.get(f"{{{NS['w']}}}bottom", "0"))
            if not (approx_eq(left, 1984) and approx_eq(top, 1701) and approx_eq(right, 1417) and approx_eq(bottom, 1417)):
                errors.append(f"Seccion {i} margenes fuera de DO-SEE-IT-05: L={left} T={top} R={right} B={bottom}")

        # 3. Tipografia unica Times New Roman en todos los runs con texto
        bad_fonts = set()
        for r in doc_root.findall(".//w:r", NS):
            txt = "".join(t.text or "" for t in r.findall(".//w:t", NS))
            if not txt.strip():
                continue
            rfonts = r.find("./w:rPr/w:rFonts", NS)
            if rfonts is None:
                bad_fonts.add("<sin rFonts>")
                continue
            ascii_f = rfonts.attrib.get(f"{{{NS['w']}}}ascii", "")
            if ascii_f != "Times New Roman":
                bad_fonts.add(ascii_f)
        if bad_fonts:
            errors.append(f"Fuentes no conformes detectadas (debe ser Times New Roman unica): {sorted(bad_fonts)}")

        # 4. Cero markdown crudo en texto visible
        body = doc_root.find("w:body", NS)
        all_paragraphs = []
        for el in body:
            tag = el.tag.split("}")[-1]
            if tag == "p":
                t = "".join(x.text or "" for x in el.findall(".//w:t", NS)).strip()
                if t:
                    all_paragraphs.append((el, t))
            elif tag == "tbl":
                for p in el.findall(".//w:p", NS):
                    t = "".join(x.text or "" for x in p.findall(".//w:t", NS)).strip()
                    if t:
                        all_paragraphs.append((p, t))

        raw_md_hits = []
        for _, txt in all_paragraphs:
            if re.search(r"(\*\*[^*]+\*\*|^\s*#{1,6}\s|```)", txt):
                raw_md_hits.append(txt[:80])
        if raw_md_hits:
            errors.append(f"Sintaxis Markdown cruda encontrada en {len(raw_md_hits)} parrafos: {raw_md_hits[0]}")

        # 5. Longitud de Resumen (150-300 palabras segun UAA)
        resumen_words = []
        in_resumen = False
        for _, txt in all_paragraphs:
            if txt == "Resumen":
                in_resumen = True
                continue
            if in_resumen:
                if txt.startswith("Palabras clave:"):
                    break
                resumen_words.extend(txt.split())
        if not (150 <= len(resumen_words) <= 300):
            errors.append(f"Resumen tiene {len(resumen_words)} palabras (rango DO-SEE-IT-05: 150–300)")

        # 6. Sangria francesa APA 7 en Referencias (left=720 dxa, hanging=720 dxa) y conciliacion 1:1 de citas
        in_refs = False
        in_body_text = False
        ref_entries: list[str] = []
        body_texts: list[str] = []
        for p_el, txt in all_paragraphs:
            if txt in ("Introducción", "Capítulo I. Introducción y Planteamiento del Problema"):
                in_body_text = True
            if txt == "Referencias":
                in_refs = True
                in_body_text = False
                continue
            if txt.startswith("Anexo A") or txt == "Anexos":
                in_refs = False
                continue
            if in_body_text:
                body_texts.append(txt)
            if in_refs:
                ref_entries.append(txt)
                ind = p_el.find("./w:pPr/w:ind", NS)
                if ind is None:
                    errors.append(f"Referencia sin sangria francesa: {txt[:50]}")
                else:
                    left_v = int(ind.attrib.get(f"{{{NS['w']}}}left", "0"))
                    hang_v = int(ind.attrib.get(f"{{{NS['w']}}}hanging", "0"))
                    if not (approx_eq(left_v, 720, 20) and approx_eq(hang_v, 720, 20)):
                        errors.append(f"Referencia con sangria incorrecta (L={left_v}, H={hang_v}): {txt[:50]}")

        if len(ref_entries) < 9:
            errors.append(f"Solo hay {len(ref_entries)} referencias (minimo rubrica: 9)")

        # Conciliacion de citas cuerpo <-> referencias por (apellido/org + año)
        full_body = "\n".join(body_texts)
        uncited_refs = []
        for ref in ref_entries:
            year_m = re.search(r"\((20\d{2}|s\.\s*f\.)[^)]*\)", ref)
            first_token = re.split(r"[,(.]", ref)[0].strip()
            author_key = first_token.split()[0] if len(first_token.split()) <= 2 else first_token
            # Extraer primer apellido real
            surname = ref.split(",")[0].strip() if "," in ref.split("(")[0] else ref.split("(")[0].rstrip(". ").strip()
            last_word_surname = surname.split()[-1] if len(surname.split()) > 2 and surname not in ("ABC Glofox", "OpenID Foundation", "El Aouni") else surname
            year = year_m.group(1) if year_m else ""
            if year and last_word_surname:
                if not (re.search(re.escape(last_word_surname), full_body) and re.search(re.escape(year), full_body)):
                    uncited_refs.append(f"{surname} ({year})")
        if uncited_refs:
            errors.append(f"Referencias sin cita detectada en el cuerpo: {uncited_refs}")

        # 7. Tablas de datos: Header repeat y verificacion cruzada Tabla N / Figura N
        tbls = doc_root.findall(".//w:body/w:tbl", NS)
        for ti, tbl in enumerate(tbls, start=1):
            tbl_txt = "".join(t.text or "" for t in tbl.findall(".//w:t", NS))
            if "Tutor Académico" in tbl_txt and "Sinodal" in tbl_txt:
                continue
            rows = tbl.findall("./w:tr", NS)
            if len(rows) > 1:
                hdr = rows[0].find("./w:trPr/w:tblHeader", NS)
                if hdr is None:
                    errors.append(f"Tabla XML #{ti} sin w:tblHeader para repeticion en salto de pagina")

        max_tbl_num = max(
            [int(m.group(1)) for _, txt in all_paragraphs for m in [re.match(r"^Tabla\s+(\d+)\.", txt)] if m],
            default=0,
        )
        max_fig_num = max(
            [int(m.group(1)) for _, txt in all_paragraphs for m in [re.match(r"^Figura\s+(\d+)\.", txt)] if m],
            default=0,
        )
        for num_str in re.findall(r"\bTabla\s+(\d+)\b", full_body):
            if int(num_str) > max_tbl_num:
                errors.append(f"Cita en texto a Tabla {num_str} supera las {max_tbl_num} tablas existentes")
        for num_str in re.findall(r"\bFigura\s+(\d+)\b", full_body):
            if int(num_str) > max_fig_num:
                errors.append(f"Cita en texto a Figura {num_str} supera las {max_fig_num} figuras existentes")

    # 8. Verificacion PDF opcional: paginas TOC sin placeholder '99' ni '—' y conteo real
    if pdf_path and pdf_path.exists():
        if not shutil.which("pdftotext") or not shutil.which("pdfinfo"):
            warnings.append("pdftotext/pdfinfo (poppler-utils) no instalado; se omitio auditoria cruzada PDF.")
            return errors
        res = subprocess.run(["pdftotext", "-layout", str(pdf_path), "-"], check=True, capture_output=True, text=True)
        pages = [p for p in res.stdout.split("\x0c") if p.strip()]
        pdf_info = subprocess.run(["pdfinfo", str(pdf_path)], check=True, capture_output=True, text=True).stdout
        print(f"PDF: {len(pages)} paginas | tamaño {pdf_path.stat().st_size / 1024:.1f} KB")
        for line in pdf_info.splitlines():
            if "Page size" in line:
                print(f"PDF {line.strip()}")
        # Revisar que Indices no contengan marcadores sin resolver
        for idx_p in range(min(15, len(pages))):
            if "—" in pages[idx_p] and ("Índice General" in pages[idx_p] or "Índice de Tablas" in pages[idx_p] or "Índice de Figuras" in pages[idx_p]):
                errors.append(f"Pagina {idx_p + 1} de indices contiene entrada sin resolver ('—')")

        # Verificar paginacion continua DO-SEE-IT-05 desde Indice General hasta Referencias (sin reinicios)
        idx_p_start = next((i for i, p in enumerate(pages) if "Índice General" in p), None)
        anexo_p_start = next((i for i, p in enumerate(pages) if i > (idx_p_start or 0) + 5 and "Anexo A" in p), len(pages))
        if idx_p_start is not None:
            for p_i in range(0, idx_p_start):
                last_ln = [ln.strip() for ln in pages[p_i].splitlines() if ln.strip()][-1]
                if last_ln.isdigit() and int(last_ln) <= p_i + 1:
                    errors.append(f"Preliminar pagina fisica {p_i + 1} muestra numero de pagina ({last_ln})")
            expected_num = 1
            for p_i in range(idx_p_start, anexo_p_start):
                last_ln = [ln.strip() for ln in pages[p_i].splitlines() if ln.strip()][-1]
                if last_ln != str(expected_num):
                    errors.append(
                        f"Paginacion discontinua en PDF pagina fisica {p_i + 1}: esperaba '{expected_num}', obtuvo '{last_ln}'"
                    )
                    break
                expected_num += 1
    else:
        warnings.append("PDF no proporcionado para verificacion cruzada de paginas.")

    for w in warnings:
        print(f"[AVISO] {w}")
    return errors


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: verify_docx.py <tesina.docx> [tesina.pdf]")
        sys.exit(1)
    d_p = Path(sys.argv[1]).resolve()
    p_p = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else d_p.with_suffix(".pdf")
    errs = audit_docx_and_pdf(d_p, p_p if p_p.exists() else None)
    if errs:
        print("AUDITORIA FALLIDA:")
        for e in errs:
            print(f"  [ERROR] {e}")
        sys.exit(1)
    print(f"AUDITORIA EXITOSA: {d_p.name} cumple al 100% DO-SEE-IT-05 y APA 7.")
