from dataclasses import dataclass, field

from .severity import Severity
from .recommendation import Recommendation

@dataclass
class CheckResult:

    name: str

    severity: Severity

    score: int

    message: str

    metrics: dict = field(default_factory=dict)

    recommendations: list[Recommendation] = field(default_factory=list)
