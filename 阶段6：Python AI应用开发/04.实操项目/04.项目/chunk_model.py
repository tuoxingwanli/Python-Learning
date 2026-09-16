from dataclasses import dataclass

@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_id: str
    source_path: str
    heading: str | None
    ordinal: int
    text: str
    content_hash: str