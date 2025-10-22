import asyncio
from pathlib import Path
from ..models import Document, DocumentType
from .base_loader import BaseLoader
from ..core_logging import get_logger

logger = get_logger("training_data_bot.pdf_loader")

class PDFLoader(BaseLoader):
    def __init__(self):
        super().__init__()
        self.supported_formats = [DocumentType.PDF]

    async def load_single(self, source):
        path = Path(source)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        content = await self._extract_pdf_text(path)
        document = Document(
            title=path.stem,
            content=content,
            source=str(path),
            doc_type=DocumentType.PDF,
            word_count=len(content.split()),
            char_count=len(content)
        )
        logger.debug(f"Loaded PDF: {document.title}")
        return document

    async def _extract_pdf_text(self, path):
        def _extract():
            try:
                import fitz
                doc = fitz.open(path)
                parts = []
                for p in range(doc.page_count):
                    page = doc[p]
                    text = page.get_text()
                    if text.strip():
                        parts.append(text)
                doc.close()
                return '\n\n'.join(parts)
            except ImportError:
                raise RuntimeError("PyMuPDF (fitz) is required for PDF extraction. Install with: pip install PyMuPDF")
        return await asyncio.to_thread(_extract)
