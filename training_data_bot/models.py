from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime
from typing import List, Any
from enum import Enum

class DocumentType(str, Enum):
    PDF = "pdf"
    DOCX = "docx"
    TXT = "txt"
    MD = "md"
    HTML = "html"
    JSON = "json"
    CSV = "csv"
    URL = "url"

class TaskType(str, Enum):
    QA_GENERATION = "qa_generation"
    CLASSIFICATION = "classification"
    SUMMARIZATION = "summarization"

class BaseEntity(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Document(BaseEntity):
    title: str
    content: str
    source: str
    doc_type: DocumentType
    word_count: int = 0
    char_count: int = 0

class Dataset(BaseEntity):
    name: str
    description: str
    examples: List[Any]
    total_examples: int = 0
    train_split: float = 0.8
    validation_split: float = 0.1
    test_split: float = 0.1
