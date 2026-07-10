from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolResult:

    success: bool
    tool_name: str
    content: Any

    metadata: dict[str, Any] = field(default_factory=dict)

    error: str | None = None

    execution_time_ms: float | None = None