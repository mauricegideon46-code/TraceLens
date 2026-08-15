from dataclasses import dataclass
from typing import Any


@dataclass
class Finding:

    # Identification
    rule_id: str
    title: str

    # Assessment
    severity: str
    confidence: str

    # Explanation
    description: str

    # Supporting information
    evidence: list[dict[str, Any]]