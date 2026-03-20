import fitz
from rapidfuzz import fuzz
import unicodedata

class Anonimizacao:
    def normalizar(self, txt: str) -> str:
        txt = unicodedata.normalize("NFD", txt)
        txt = ''.join(c for c in txt if unicodedata.category(c) != 'Mn')
        return txt.lower().strip()

    def anonmizate_file(self, file_name, termo):
        termo_norm = self.normalizar(termo)

        doc = fitz.open(f"dados/{file_name}")

        for page in doc:
            texto = page.get_text("text")

            # percorre linha por linha do texto
            for linha in texto.splitlines():
                linha_norm = self.normalizar(linha)

                score = fuzz.partial_ratio(termo_norm, linha_norm)

                # ajuste o threshold conforme necessário
                if score >= 85:
                    # usa o texto ORIGINAL da linha para localizar no PDF
                    areas = page.search_for(linha)

                    for area in areas:
                        page.add_redact_annot(area, fill=(0, 0, 0))

            # aplica a redação UMA VEZ por página
            page.apply_redactions()

        doc.save(f"dados/AN{file_name}")
        doc.close()

Anonimizacao().anonmizate_file("Historia_PDF.pdf","Cael")