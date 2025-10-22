import asyncio
from abc import ABC, abstractmethod
from typing import List
from ..models import DocumentType, Document
from pathlib import Path
from ..core_logging import get_logger

logger = get_logger("training_data_bot.loader")

class BaseLoader(ABC):
    def __init__(self):
        self.supported_formats: List[DocumentType] = []

    @abstractmethod
    async def load_single(self, source, **kwargs) -> Document:
        raise NotImplementedError

    async def load_multiple(self, sources, max_workers=4):
        semaphore = asyncio.Semaphore(max_workers)
        async def _load(s):
            async with semaphore:
                return await self.load_single(s)
        tasks = [_load(s) for s in sources]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        # filter exceptions
        return [r for r in results if not isinstance(r, Exception)]
