# 📄 Anonimização de PDFs com Fuzzy Matching

Este projeto demonstra uma abordagem simples e eficiente para **anonimização de dados sensíveis em arquivos PDF**, utilizando busca aproximada (*fuzzy matching*) para identificar termos mesmo com pequenas variações.

OBS.: Conteúdo destacado de um projeto comercial

---

## 🚀 Objetivo

O objetivo é permitir a **remoção (redação)** de informações sensíveis (como nomes próprios) em documentos PDF, mesmo quando:

- Há variações de escrita
- Existem acentos diferentes
- O texto não está exatamente igual ao termo buscado

---

## 🧠 Como funciona

O processo de anonimização segue os seguintes passos:

1. **Normalização de texto**
   - Remove acentos
   - Converte para minúsculas
   - Padroniza o texto para comparação

2. **Leitura do PDF**
   - Utiliza a biblioteca `PyMuPDF (fitz)` para extrair texto por página

3. **Comparação com fuzzy matching**
   - Usa `rapidfuzz` para encontrar similaridade entre o termo e linhas do PDF
   - Threshold configurável (atualmente ≥ 85)

4. **Redação (anonimização)**
   - Localiza a posição do texto original no PDF
   - Aplica uma tarja preta sobre o conteúdo sensível

5. **Exportação**
   - Gera um novo PDF anonimizado

---

## 🛠️ Tecnologias utilizadas

- `PyMuPDF (fitz)` → Manipulação de PDFs
- `rapidfuzz` → Comparação fuzzy de strings
- `unicodedata` → Normalização de texto

---

## 📦 Instalação

```bash
pip install pymupdf rapidfuzz
```

---

## 📁 Estrutura esperada

```
/dados
  ├── Historia_PDF.pdf
  └── ANHistoria_PDF.pdf (gerado)
```

---

## ▶️ Como usar

```python
Anonimizacao().anonmizate_file("Historia_PDF.pdf", "Cael")
```

### Parâmetros:

| Parâmetro   | Descrição |
|------------|----------|
| `file_name` | Nome do arquivo PDF dentro da pasta `dados/` |
| `termo`     | Texto a ser anonimizado |

---

## ⚙️ Código principal

```python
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

            for linha in texto.splitlines():
                linha_norm = self.normalizar(linha)

                score = fuzz.partial_ratio(termo_norm, linha_norm)

                if score >= 85:
                    areas = page.search_for(linha)

                    for area in areas:
                        page.add_redact_annot(area, fill=(0, 0, 0))

            page.apply_redactions()

        doc.save(f"dados/AN{file_name}")
        doc.close()
```

---

## 🔍 Exemplo prático

**Entrada:**
```
Cael atravessou a floresta
```

**Saída no PDF:**
```
██████████████████████████
```

Mesmo que o texto esteja como:
```
Caél atravessou a floresta
```

→ Ainda será identificado graças à normalização + fuzzy match.

---

## ⚠️ Limitações

- A busca é feita por **linha**, não por palavra isolada
- Pode haver **falsos positivos** dependendo do threshold
- PDFs com layout complexo (colunas, tabelas) podem impactar a precisão
- Não trata OCR (PDFs escaneados)

---

## 💡 Possíveis melhorias

- Detecção por palavra/token ao invés de linha inteira
- Suporte a múltiplos termos simultaneamente
- Ajuste dinâmico de threshold
- Integração com OCR (ex: Tesseract)
- Interface web para upload e anonimização
- Logs e auditoria de anonimização

---

## 📌 Considerações

Este projeto é uma **prova de conceito (PoC)** e pode ser evoluído para cenários reais como:

- LGPD / anonimização de dados pessoais
- Sanitização de documentos médicos
- Remoção de informações sensíveis em contratos

---

## 👨‍💻 Autor

Projeto desenvolvido como demonstração técnica de anonimização de documentos utilizando Python.
https://github.com/ViniMapelli
https://www.linkedin.com/in/vinicius-mapelli-antunes/

