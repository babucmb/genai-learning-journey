# Document Section Extractor (.docx)

A Python and Gradio application built for Google Colab (GPU) that extracts factual sections from **PDF** and **DOCX** documents—including scanned PDF pages via OCR—using **4-bit quantized `Qwen/Qwen2.5-7B-Instruct`**, merges and deduplicates extracted points, and exports a formatted **Word (`.docx`)** document.

## Features

- **Multi-Format & OCR Document Ingestion:** Reads `.docx` paragraphs and tables (`python-docx`) and `.pdf` pages (`pypdf`), falling back to 200 DPI image rendering (`pdf2image`) and Tesseract OCR (`pytesseract`) on pages with fewer than 40 extracted characters.
- **Chunked Factual Extraction:** Splits document text into 950-word chunks with a 100-word overlap and prompts `Qwen/Qwen2.5-7B-Instruct` (loaded in 4-bit `nf4` via `BitsAndBytesConfig` at low temperature `0.1`, `do_sample=False`) to extract section headings and factual points without inventing details.
- **Section Merging & Deduplication:** Groups extracted sections across chunks case-insensitively and deduplicates sections containing more than 15 points using the LLM while preserving distinct facts, numbers, dates, and requirements.
- **Formatted `.docx` Export:** Generates a Word document with 1-inch margins, `Calibri` typography, centered/left-aligned 16pt bold title and section headings, and 11pt justified body/bullet text (`1.15` line spacing).
- **Interactive Gradio Interface:** Provides a web UI (`gr.Interface`) with file upload (`.pdf`, `.docx`), `.docx` file download, status messages, and a public share link when launched in Colab.

## Project Structure

```text
.
├── document_section_extractor.ipynb   # Colab notebook containing the pipeline and Gradio app
└── README.md                          # Project documentation
```

## Prerequisites

- **Python 3.10+** and a **CUDA-enabled GPU** (tested on **NVIDIA Tesla T4** in Google Colab) for 4-bit model inference with `bitsandbytes` and `torch`.
- **System Binaries** (required for OCR and PDF-to-image conversion):
  - **Tesseract OCR** (`tesseract-ocr`)
  - **Poppler** (`poppler-utils`, required by `pdf2image.convert_from_path`)
- **Hugging Face Access** (if required by the environment/model hub for `Qwen/Qwen2.5-7B-Instruct`).

## Installation

### 1. Install System Dependencies (Google Colab / Ubuntu)

```bash
apt-get update && apt-get install -y tesseract-ocr poppler-utils
```

### 2. Install Python Libraries

```bash
pip install torch transformers bitsandbytes accelerate gradio python-docx pypdf pdf2image pytesseract
```

## Running the Project

1. Open the notebook in **Google Colab** (or Jupyter) and ensure a **GPU runtime** (such as a **T4**) is selected.
2. Run the cells in order:
   - Import dependencies and verify GPU availability (`torch.cuda.is_available()`).
   - Load `Qwen/Qwen2.5-7B-Instruct` with `BitsAndBytesConfig` (`load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`, `bnb_4bit_compute_dtype=torch.float16`, `device_map="auto"`).
   - Define the document readers, chunker, parser, section merger, `.docx` formatter, and Gradio interface.
3. Launch the Gradio app (`ui.launch(share=True, debug=False)`), upload a `.pdf` or `.docx` file, and download the generated `<filename>_output.docx` file from `/content/`.

## Notes & Known Quirks in the Notebook

- **Output Path:** The pipeline writes output files to `/content/{base_name}_output.docx`, which matches Google Colab's default working directory. Update `out_path` if running outside `/content`.
- **Notebook Cell Order:** In the final cell, `ui.launch(share=True, debug=False)` is called before the second definition of `run_pipeline`, and `parse_tagged_output` / `extract_from_chunk` appear in two cells—running cells sequentially from top to bottom ensures all helper functions are defined first.
- **Strict Extraction Prompting:** `ask_model` uses a system prompt and low temperature (`0.1`) to stay close to source text rather than summarizing creatively.
