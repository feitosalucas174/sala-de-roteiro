import json
from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document
from exportar import exportar

raiz = Path(__file__).resolve().parents[1]
dados = json.loads((raiz / "exemplo.json").read_text(encoding="utf8"))
dados["blocos"][-1]["aprovado"] = True
dados["blocos"].append(dict(id="B06", tipo="acao", texto="privado", aprovado=False))
with TemporaryDirectory() as pasta:
    for formato in ("teatro", "audiovisual"):
        dados["formato"] = formato
        destino = Path(pasta) / (formato + ".docx")
        exportar(dados, destino)
        doc = Document(destino)
        assert [p.text for p in doc.paragraphs] == [b["texto"] for b in dados["blocos"][:4]]
        assert doc.paragraphs[1].runs[0].italic
        try:
            exportar(dados, destino)
        except FileExistsError:
            pass
        else:
            raise AssertionError("Arquivo sobrescrito")
print("OK")
