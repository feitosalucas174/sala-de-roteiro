"""Gera um DOCX de leitura sem enviar dados pela rede."""
import json
import sys
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt


def exportar(dados, destino):
    if dados["formato"] not in ("teatro", "audiovisual"):
        raise ValueError("Use teatro ou audiovisual")
    filme = dados["formato"] == "audiovisual"
    doc = Document()
    fonte = doc.styles["Normal"].font
    fonte.name = "Courier New" if filme else "Georgia"
    fonte.size = Pt(12)
    ids = set()
    anterior = None
    for b in dados["blocos"]:
        chave, tipo = b["id"], b["tipo"]
        if not chave or chave in ids:
            raise ValueError(f"ID vazio ou duplicado em {chave}")
        ids.add(chave)
        if tipo == "nota" or b.get("aprovado") is not True:
            print("Omitido", chave)
            continue
        if tipo not in ("titulo", "cena", "acao", "rubrica", "personagem", "fala"):
            raise ValueError(chave)
        if anterior == "personagem" and tipo != "fala":
            raise ValueError("Personagem sem fala aprovada")
        if tipo == "fala" and anterior not in ("personagem", "fala"):
            raise ValueError(f"Fala sem personagem em {chave}")
        p = doc.add_paragraph()
        r = p.add_run(b["texto"])
        r.italic = tipo == "rubrica"
        r.bold = tipo in ("titulo", "cena", "personagem")
        fmt = p.paragraph_format
        fmt.keep_with_next = r.bold
        if tipo == "personagem":
            fmt.space_after = Pt(0)
        if filme and tipo in ("personagem", "fala"):
            fmt.left_indent = Cm(5 if tipo == "personagem" else 3)
            fmt.right_indent = Cm(2)
        anterior = tipo
    if anterior in (None, "personagem"):
        raise ValueError("Documento vazio ou personagem sem fala aprovada")
    with Path(destino).open("xb") as arquivo:
        doc.save(arquivo)


if __name__ == "__main__":
    exportar(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")), sys.argv[2])
