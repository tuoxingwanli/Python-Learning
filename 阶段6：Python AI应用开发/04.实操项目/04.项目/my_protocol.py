from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class GenerationRequest:
    system: str
    user: str
    max_output_tokens: int
    request_id: str

@dataclass(frozen=True)
class GenerationResult:
    text: str
    model:str
    input_tokens: int | None
    output_tokens: int | None
    latency: float

class TextGenerator(Protocol):
    def generator(self, request: GenerationRequest) ->GenerationResult: 
        pass
