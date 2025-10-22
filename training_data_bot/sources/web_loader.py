import httpx, asyncio
from urllib.parse import urlparse
from ..models import Document, DocumentType
from .base_loader import BaseLoader
from ..core_logging import get_logger

logger = get_logger("training_data_bot.web_loader")

class WebLoader(BaseLoader):
    def __init__(self):
        super().__init__()
        self.supported_formats = [DocumentType.URL]

    async def load_single(self, source):
        if not source.startswith(('http://', 'https://')):
            raise ValueError(f"Invalid URL: {source}")
        content = await self._fetch_url_content(source)
        title = self._extract_title(source, content)
        document = Document(
            title=title,
            content=content,
            source=source,
            doc_type=DocumentType.URL,
            word_count=len(content.split()),
            char_count=len(content)
        )
        logger.debug(f"Loaded URL: {title}")
        return document

    async def _fetch_url_content(self, url):
        async with httpx.AsyncClient(timeout=20.0) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            ctype = resp.headers.get('content-type','').lower()
            if 'text/html' in ctype:
                return self._extract_html_text(resp.text)
            return resp.text

    def _extract_html_text(self, html):
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            for s in soup(['script','style']):
                s.decompose()
            return ' '.join(soup.stripped_strings)
        except Exception:
            return html

    def _extract_title(self, url, content):
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(content, 'html.parser')
            title_tag = soup.find('title')
            if title_tag and title_tag.text.strip():
                return title_tag.text.strip()
        except Exception:
            pass
        parsed = urlparse(url)
        return parsed.netloc + parsed.path
