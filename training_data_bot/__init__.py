"""Training Data Bot - simplified sample package.

Public API:
- TrainingDataBot
- UnifiedLoader, DocumentLoader, PDFLoader, WebLoader
- export_dataset_jsonl
"""
from .bot import TrainingDataBot
from .sources import UnifiedLoader, DocumentLoader, PDFLoader, WebLoader
from .exporter import export_dataset_jsonl

__all__ = [
    "TrainingDataBot",
    "UnifiedLoader", "DocumentLoader", "PDFLoader", "WebLoader",
    "export_dataset_jsonl",
]
