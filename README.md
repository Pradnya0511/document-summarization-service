# Document Summarization Service

**Author:** Pradnya Amol More (L1-07)

A FastAPI REST API that accepts PDF and DOCX files, extracts text, splits long text into chunks, and returns an extractive summary in JSON format.

## Features

- PDF (`PyMuPDF`) and DOCX (`python-docx`) text ingestion
- Word-boundary text chunking (~2,500 characters per chunk)
- Configurable summary styles: `short`, `detailed`, and `bullets`
- Interactive Swagger UI documentation at `/docs`

## Setup & Run

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   py -m uvicorn app.main:app --reload
