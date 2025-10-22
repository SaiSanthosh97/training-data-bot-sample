import asyncio, json, csv
from pathlib import Path
from ..models import Document, DocumentType
from .base_loader import BaseLoader
from ..core_logging import get_logger

logger = get_logger("training_data_bot.document_loader")

class DocumentLoader(BaseLoader):
    def __init__(self):
        super().__init__()
        self.supported_formats = [
            DocumentType.TXT, DocumentType.MD, DocumentType.HTML,
            DocumentType.JSON, DocumentType.CSV, DocumentType.DOCX
        ]

    async def load_single(self, source, encoding='utf-8'):
        path = Path(source)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        suffix = path.suffix.lower().lstrip('.')
        doc_type = DocumentType(suffix) if suffix in DocumentType._value2member_map_ else DocumentType.TXT
        if doc_type == DocumentType.TXT or doc_type == DocumentType.MD:
            content = await asyncio.to_thread(path.read_text, encoding=encoding)
        elif doc_type == DocumentType.HTML:
            try:
                from bs4 import BeautifulSoup
                text = await asyncio.to_thread(path.read_text, encoding=encoding)
                soup = BeautifulSoup(text, 'html.parser')
                for s in soup(['script','style']):
                    s.decompose()
                content = soup.get_text(separator=' ')
            except Exception:
                content = await asyncio.to_thread(path.read_text, encoding=encoding)
        elif doc_type == DocumentType.JSON:
            content = await asyncio.to_thread(lambda: json.dumps(json.load(open(path, 'r', encoding=encoding))))
        elif doc_type == DocumentType.CSV:
            lines = []
            with open(path, 'r', encoding=encoding, newline='') as f:
                reader = csv.reader(f)
                for row in reader:
                    lines.append(', '.join(row))
            content = '\n'.join(lines)
        elif doc_type == DocumentType.DOCX:
            try:
                from docx import Document as Docx
                doc = Docx(path)
                content = '\n'.join([p.text for p in doc.paragraphs if p.text.strip()])
            except Exception as e:
                raise RuntimeError("python-docx is required for DOCX support") from e
        else:
            content = await asyncio.to_thread(path.read_text, encoding=encoding)

        document = Document(
            title=path.stem,
            content=content,
            source=str(path),
            doc_type=doc_type,
            word_count=len(content.split()),
            char_count=len(content)
        )
        logger.debug(f"Loaded document: {document.title}")
        return document
