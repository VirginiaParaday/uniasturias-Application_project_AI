from dataclasses import dataclass

from datetime import date

from src.domain.entities.base_entity import BaseEntity

from src.domain.value_objects.document_type import DocumentType
from src.domain.value_objects.legal_area import LegalArea
from src.domain.value_objects.jurisdiction import Jurisdiction
from src.domain.value_objects.document_status import DocumentStatus


@dataclass
class LegalDocument(BaseEntity):

    title: str

    document_type: DocumentType

    legal_area: LegalArea

    jurisdiction: Jurisdiction

    status: DocumentStatus

    source: str

    language: str

    country: str

    version: str

    published_at: date | None

    content: str