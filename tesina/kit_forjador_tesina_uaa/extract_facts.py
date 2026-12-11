#!/usr/bin/env python3
"""Extractor auxiliar para inspeccionar texto y tablas de cualquier borrador DOCX sin copiar estilos."""

from __future__ import annotations

import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def extract_docx(docx_path: Path, out_txt: Path | None = None) -> str:
    """Extrae parrafos y tablas de un archivo .docx a texto plano legible."""
    lines: list[str] = []
    with zipfile.ZipFile(docx_path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        body = root.find("w:body", NS)
        idx = 0
        for el in body:
            tag = el.tag.split("}")[-1]
            if tag == "p":
                txt = "".join(t.text or "" for t in el.findall(".//w:t", NS)).strip()
                if txt:
                    lines.append(f"P{idx}: {txt}")
                idx += 1
            elif tag == "tbl":
                rows = [
                    " | ".join(
                        " ".join("".join(t.text or "" for t in tc.findall(".//w:t", NS)).split())
                        for tc in tr.findall(".//w:tc", NS)
                    )
                    for tr in el.findall(".//w:tr", NS)
                ]
                lines.append("TBL:\n  " + "\n  ".join(rows))

    result = "\n".join(lines)
    if out_txt is not None:
        out_txt.parent.mkdir(parents=True, exist_ok=True)
        out_txt.write_text(result, encoding="utf-8")
    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: extract_facts.py <documento.docx> [salida.txt]")
        sys.exit(1)
    src = Path(sys.argv[1]).resolve()
    dst = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
    text = extract_docx(src, dst)
    if dst:
        print(f"Extraido a {dst} ({len(text.splitlines())} lineas)")
    else:
        print(text)
