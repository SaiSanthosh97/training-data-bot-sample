from pathlib import Path
from .base_loader import BaseLoader
from .document_loader import DocumentLoader
from .pdf_loader import PDFLoader
from .web_loader import WebLoader
from ..models import DocumentType

class UnifiedLoader(BaseLoader):
    def __init__(self):
        super().__init__()
        self.document_loader = DocumentLoader()
        self.pdf_loader = PDFLoader()
        self.web_loader = WebLoader()
        self.supported_formats = list(DocumentType)

    def _get_loader_for(self, source):
        if isinstance(source, str) and source.startswith(('http://','https://')):
            return self.web_loader
        p = Path(source)
        if not p.exists():
            raise FileNotFoundError(source)
        suffix = p.suffix.lower().lstrip('.')
        if suffix == 'pdf':
            return self.pdf_loader
        return self.document_loader

    async def load_single(self, source):
        loader = self._get_loader_for(source)
        return await loader.load_single(source)
