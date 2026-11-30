---
name: markitdown-extractor
description: >-
  Microsoft MarkItDown document conversion and multimodal text extraction engine. Converts PDF, DOCX, PPTX, XLSX, HTML, and images into clean, structured Markdown, with automatic detection of scanned raster documents vs. digital text layers, and vision fallback for handwritten manuscripts and scans.
---

# MarkItDown Document & Manuscript Extraction Engine

Comprehensive operational guide for converting multi-format documents (PDF, DOCX, PPTX, XLSX, HTML, and images) to clean, structured Markdown using Microsoft's MarkItDown (`microsoft/markitdown`), paired with a robust multimodal vision fallback for scanned documents and handwritten manuscripts.

---

## 1. Installation & Environment Verification

MarkItDown is installed via Python package manager:

```bash
# Core package (PDF, Word, Excel, PowerPoint, HTML, Plain text)
python -m pip install markitdown

# Full package with optional dependencies (Audio transcription, EXIF, etc.)
python -m pip install "markitdown[all]"
```

Verify installation:
```python
import markitdown
print(markitdown.__version__)
```

---

## 2. Document Processing & Routing Matrix

| Document Category | Underlying Content | MarkItDown Mechanism | Expected Behavior | Fallback Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **Digital PDF** | Embedded text streams | `pdfminer` / `pdfplumber` | Fast, high-accuracy Markdown text | Extract tables directly with `pdfplumber` if needed |
| **Scanned PDF** | Raster images inside PDF | `pdfminer` (looks for font glyphs) | **Returns empty text (`0 bytes`)** | **Multimodal Vision Fallback** (Extract page images & transcribe) |
| **Handwritten Images** | JPG, PNG, TIFF | `ImageConverter` (EXIF metadata only) | No text extracted by default | **Multimodal LLM Vision** (Agent vision or `llm_client`) |
| **Office Documents** | DOCX, PPTX, XLSX | Native XML chunk parsers | Full Markdown tables and headings | Direct output |
| **HTML / Web Pages** | HTML DOM | BeautifulSoup & Markdownify | Clean sanitized Markdown | Direct output |

---

## 3. The Core Challenge: Scanned vs. Digital Documents

### Root Cause of Empty Output (`0 bytes`)
MarkItDown's `PdfConverter` utilizes `pdfminer.six` and `pdfplumber` to parse digital character streams:
- In **digital PDFs**, font encodings and character streams map directly to Unicode strings.
- In **scanned PDFs and historical manuscripts**, each page is a raster graphic (pixel matrix). Neither `pdfminer` nor standard `markitdown` includes an offline OCR engine (e.g., Tesseract) out of the box.
- Therefore, running `MarkItDown().convert("scanned_manuscript.pdf")` returns an empty string without raising an exception.

### The Hybrid Solution
To guarantee complete and accurate extraction across all document types, employ the **Two-Tier Hybrid Pipeline**:

```
[Input Document]
       │
       ▼
[Tier 1: MarkItDown Native Parse]
       │
       ├──> If text_content.strip() is NOT empty ──> [Return Structured Markdown]
       │
       └──> If text_content.strip() is EMPTY (Scanned/Raster)
                 │
                 ▼
       [Tier 2: Multimodal Vision Engine]
                 │
                 ├── Option A: MarkItDown LLM Client (MarkItDown(llm_client=..., llm_model=...))
                 └── Option B: Direct Antigravity / Gemini Multimodal Vision API
```

---

## 4. Production Code Patterns

### Standard Extraction with Automatic Fallback Detection

```python
import os
from markitdown import MarkItDown

def convert_document(file_path: str, vision_agent=None) -> str:
    """
    Extracts text to Markdown using MarkItDown, with automatic detection
    and fallback for scanned or image-based files.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    md = MarkItDown()
    try:
        result = md.convert(file_path)
        content = result.text_content.strip()

        # If content extracted successfully, return it
        if content:
            return content

    except Exception as e:
        print(f"MarkItDown native parse encountered an issue: {e}")

    # Fallback: Document is a scan, manuscript, or image-only PDF
    print(f"[Fallback Triggered] '{file_path}' has no digital text layer. Engaging Vision Engine...")
    return execute_vision_transcription(file_path)


def execute_vision_transcription(file_path: str) -> str:
    """
    Handles scanned PDFs and historical manuscripts via multimodal vision.
    For PDFs, render pages as high-resolution images, then transcribe.
    """
    # 1. In Antigravity / Agentic environment: Delegate to multimodal vision
    # 2. In standalone Python: Invoke MarkItDown with LLM client:
    #    client = OpenAI() # or Google Gemini client
    #    md_vision = MarkItDown(llm_client=client, llm_model="gpt-4o")
    #    return md_vision.convert(file_path).text_content
    pass
```

---

## 5. Arabic Manuscript & Archival Transcription Standards

When processing historical Arabic manuscripts, codices, and archival records:

1. **RTL Formatting Wrapper:** Always encapsulate Arabic Markdown output inside `<div dir="rtl">` to ensure correct rendering.
2. **Folio & Plate Identification:** Explicitly document folio numbers (e.g., `اللوحة رقم 10/62`, وجه/ظهر, Recto/Verso).
3. **Palaeographic Elements:**
   - **Main Text (المتن):** Transcribe with high fidelity, maintaining authentic diacritics and archaic spelling variants.
   - **Colophons & Endowments (الوقفيات والسماعات):** Isolate endowment notes (حبس/وقف), certificates of audition (سماع), and authorizations (إجازة) in dedicated sub-sections.
   - **Marginalia & Corrections (الخرجات والحواشي):** Label marginal notes as `[حاشية جانبية]` or `[خرجة تصحيحية]`.
   - **Seals & Ownership Stamps (الأختام والتملكات):** Transcribe textual engravings inside stamps with their geometric descriptions (e.g., ختم بيضاوي: «مكتبة علماء القرويين بفاس»).
4. **Numeral Representation:** Maintain Arabic-Indic numerals as found in the manuscript, while utilizing English numerals (`0-9`) for technical and catalogue indexing in accordance with agency standards.
