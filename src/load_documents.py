from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_documents(data_dir: str = "data"):
    docs = []
    data_path = Path(data_dir)

    if not data_path.exists():
        raise FileNotFoundError(f"Data folder not found: {data_dir}")

    for file_path in data_path.rglob("*"):
        suffix = file_path.suffix.lower()

        if suffix in [".txt", ".md"]:
            loader = TextLoader(str(file_path), encoding="utf-8")
            docs.extend(loader.load())

        elif suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
            docs.extend(loader.load())

    if not docs:
        raise ValueError("No documents found. Add .txt, .md, or .pdf files inside the data folder.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(docs)
    print(f"Loaded {len(docs)} document pages/files.")
    print(f"Created {len(chunks)} text chunks.")

    return chunks