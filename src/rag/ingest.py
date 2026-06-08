"""Load documents (PDF, TXT, MD) from disk into plain text."""
from dataclasses import dataclass
from pathlib import Path

SUPPORTED_EXTENSIONS = {".pdf", ".txt", ".md"}


@dataclass
class Document:
    """A loaded source document, before chunking."""

    source: str   # relative path, used for citations
    text: str


def _read_pdf(path: Path) -> str:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def load_document(path: Path, base_dir: Path | None = None) -> Document:
    source = str(path.relative_to(base_dir)) if base_dir else path.name
    if path.suffix.lower() == ".pdf":
        text = _read_pdf(path)
    else:
        text = _read_text(path)
    return Document(source=source, text=text)


def load_directory(directory: str | Path) -> list[Document]:
    """Recursively load every supported file under `directory`."""
    base = Path(directory)
    if not base.is_dir():
        raise NotADirectoryError(f"Not a directory: {base}")
    docs = []
    for path in sorted(base.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            doc = load_document(path, base_dir=base)
            if doc.text.strip():
                docs.append(doc)
    return docs
