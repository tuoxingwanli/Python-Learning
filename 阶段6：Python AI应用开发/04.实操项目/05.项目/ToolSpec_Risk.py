from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Callable

class Risk(StrEnum):
    READ = "read"
    WRITE_REVERSIBLE = "write_reversible"
    WRITE_IRREVERSIBLE = "write_irreversible"

@dataclass(frozen=True)
class ToolSpec:
    name: str
    risk: Risk
    handler: Callable[[dict[str, Any]], dict[str, Any]]
    requires_confirmation: bool
    timeout_seconds: float