Document Summarization Service

A Python-based REST API built using FastAPI that accepts PDF and DOCX documents, extracts text, divides long documents into smaller chunks and generates summaries.

1. Project Overview

The Document Summarization Service is designed to save users' time by automatically summarizing lengthy documents.

Users can upload PDF or DOCX files and receive a summarized version of the document in their preferred format.

This project uses a local extractive summarization approach and does not require a paid AI API key.

2. Project Objective

The main objectives are:

- Accept PDF and DOCX documents.
- Extract readable text from documents.
- Divide long text into smaller chunks.
- Generate summaries using important sentences.
- Provide configurable summary styles.
- Return results through a REST API in JSON format.

3. Technologies Used

- Python: Main programming language.
- FastAPI: Framework used to build REST APIs.
- PyMuPDF: Extracts text from PDF files.
- python-docx: Extracts text from Word documents.
- Uvicorn: Runs the application server.
- python-multipart: Supports document uploads.
- Counter: Counts word frequency.
- JSON: Returns structured API responses.

4. Features

- PDF document upload.
- DOCX document upload.
- Automatic text extraction.
- Text chunking (approximately 2,500 characters per chunk).
- Three configurable summary styles:
  - Short summary
  - Detailed summary
  - Bullet-point summary
- Word count information.
- Number of chunks created.
- JSON response generation.
- File validation and error handling.
- Interactive API documentation using Swagger.

5. Project Folder Structure

document-summarization-service/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── examples/
│   └── sample_request.txt
│
├── requirements.txt
│
└── README.md 

6. Installation and Setup

Step 1: Clone the repository

https://github.com/Pradnya0511/document-summarization-service

Step 2: Open the project folder

cd document-summarization-service

Step 3: Create a virtual environment

python -m venv .venv

Step 4: Activate the virtual environment

For Windows PowerShell:

.\.venv\Scripts\Activate.ps1

Step 5: Install dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt

7. Run the Application

Start the FastAPI server using:

uvicorn app.main:app --reload

Open these URLs in your browser:

- API Home: http://127.0.0.1:8000/
- Interactive API Documentation: http://127.0.0.1:8000/docs

8. API Endpoints

GET /

Checks whether the application is running.

POST /summarize

Accepts a PDF or DOCX document and generates a summary.

Input parameters:

- "file": Uploaded PDF or DOCX document.
- "style": Summary format.

Available summary styles:

- "short"
- "detailed"
- "bullets"

The default summary style is "short".

9. Example API Requests

Short Summary

curl -X POST "http://127.0.0.1:8000/summarize" -F "file=@sample.pdf"

Detailed Summary

curl -X POST "http://127.0.0.1:8000/summarize?style=detailed" -F "file=@sample.docx"

Bullet-Point Summary

curl -X POST "http://127.0.0.1:8000/summarize?style=bullets" -F "file=@sample.pdf"

10. Example JSON Response

{
  "filename": "sample.pdf",
  "style": "bullets",
  "word_count": 1840,
  "chunks_created": 2,
  "summary": "- First important point from the document.\n- Another important point."
}

11. How the Application Works

1. User uploads a PDF or DOCX document.
2. FastAPI receives the uploaded file.
3. PyMuPDF or python-docx extracts the text.
4. The chunk_text() function divides long text into smaller chunks.
5. The summarize_text() function calculates word frequency and scores sentences.
6. Important sentences are selected according to the chosen summary style.
7. The API returns the final summary in JSON format.

12. Error Handling

The application handles:

- Unsupported file formats.
- Empty uploaded files.
- Unreadable PDF documents.
- Unreadable DOCX documents.
- Documents without readable text.

Appropriate HTTP error messages are returned for invalid inputs.

13. Limitations

- The current version uses extractive summarization.
- It selects sentences from the original document instead of generating completely new sentences.
- Scanned PDFs require OCR support, which is not included.
- Summary accuracy may vary depending on the document content.

14. Future Improvements

- Add OCR support for scanned PDFs.
- Add authentication.
- Add file-size restrictions.
- Improve text chunking with overlap.
- Add automated testing and logging.
- Integrate an optional AI summarization provider.

15. Conclusion

The Document Summarization Service provides an easy way to process long PDF and DOCX documents and generate shorter summaries.

It demonstrates practical skills in Python, FastAPI, document processing, text extraction, chunking, extractive summarization and REST API development.

Project Status: Completed Learning Project.
