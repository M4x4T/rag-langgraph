from pathlib import Path
import pdfplumber

# Путь к корню проекта rag_langgraph
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Путь к папке data
DATA_DIR = PROJECT_ROOT / "data"

pdf_files = DATA_DIR.glob("*.pdf")

parsed_data = []

for path in pdf_files:
    with pdfplumber.open(path) as pdf:
        parsed_data.extend(
            text_parser(page)
            for page in pdf.pages
        )
def process_document(parsed_data, chunk_size, overlap):
    all_chunks = []
    for page in parsed_data:
        sentences = nltk.sent_tokenize(page["text"])
        chunks = chunk_text(sentences, chunk_size, overlap)
        for i, chunk in enumerate(chunks):
            dict_chunk = {"page": page["page"], "chunk": chunk}
            all_chunks.append(dict_chunk)
    return all_chunks        

processed_chunks = process_document(parsed_data, chunk_size=100, overlap=20)