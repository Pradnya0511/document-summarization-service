from collections import Counter
from io import BytesIO
import re

from docx import Document
from fastapi import FastAPI, File, HTTPException, Query, UploadFile
import fitz  # PyMuPDF

app = FastAPI(
    title="Document Summarization Service",
    description="Upload a PDF or DOCX and receive a summary.",
    version="1.0.0",
)


def extract_pdf(data: bytes) -> str:
    """Extract text from all pages of a PDF."""
    try:
        pdf = fitz.open(stream=data, filetype="pdf")
        return "\n".join(page.get_text() for page in pdf)
    except Exception as exc:
        raise ValueError("Could not read this PDF file.") from exc


def extract_docx(data: bytes) -> str:
    """Extract paragraphs from a DOCX file."""
    try:
        document = Document(BytesIO(data))
        return "\n".join(p.text for p in document.paragraphs if p.text.strip())
    except Exception as exc:
        raise ValueError("Could not read this DOCX file.") from exc


def chunk_text(text: str, max_chars: int = 2500) -> list[str]:
    """Split text into chunks without cutting words in half."""
    words = text.split()
    chunks: list[str] = []
    current: list[str] = []

    for word in words:
        candidate = " ".join(current + [word])
        if len(candidate) > max_chars and current:
            chunks.append(" ".join(current))
            current = [word]
        else:
            current.append(word)

    if current:
        chunks.append(" ".join(current))

    return chunks


def summarize_text(text: str, style: str) -> str:
    """Select important sentences using simple word-frequency scoring."""
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    if not sentences:
        return text.strip()[:500]

    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    common_words = {
        "the", "and", "for", "that", "with", "this", "from", "are",
        "was", "were", "has", "have", "had", "your", "their", "they",
        "its", "into", "than", "then", "also", "which", "when", "where",
        "what", "who", "but", "not", "you",
    }
    counts = Counter(w for w in words if w not in common_words)

    scored: list[tuple[int, int, str]] = []
    for index, sentence in enumerate(sentences):
        sentence_words = re.findall(r"\b[a-zA-Z]{3,}\b", sentence.lower())
        score = sum(counts[w] for w in sentence_words)
        scored.append((score, index, sentence))

    if style == "short":
        count = max(1, min(3, len(sentences)))
    elif style == "detailed":
        count = max(1, min(8, (len(sentences) + 2) // 3))
    else:  # bullets
        count = max(1, min(5, len(sentences)))

    chosen = sorted(sorted(scored, reverse=True)[:count], key=lambda item: item[1])
    selected = [item[2] for item in chosen]

    if style == "bullets":
        return "\n".join(f"- {sentence}" for sentence in selected)
    return " ".join(selected)


@app.get("/")
def home():
    return {"message": "Document Summarization API is running"}


@app.post("/summarize")
async def summarize_document(
    file: UploadFile = File(...),
    style: str = Query("short", enum=["short", "detailed", "bullets"]),
):
    filename = (file.filename or "").lower()
    if not (filename.endswith(".pdf") or filename.endswith(".docx")):
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Upload a PDF or DOCX file.",
        )

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    try:
        if filename.endswith(".pdf"):
            extracted_text = extract_pdf(data)
        else:
            extracted_text = extract_docx(data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found. Scanned PDFs need OCR.",
        )

    chunks = chunk_text(extracted_text)
    chunk_summaries = [summarize_text(chunk, style) for chunk in chunks]
    final_summary = summarize_text(" ".join(chunk_summaries), style)

    return {
        "filename": file.filename,
        "style": style,
        "word_count": len(extracted_text.split()),
        "chunks_created": len(chunks),
        "summary": final_summary,
          }
