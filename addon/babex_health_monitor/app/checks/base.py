from abc import ABC, abstractmethod

from ..models.result import CheckResult
from ..models.severity import Severity

class BaseCheck(ABC):

    NAME = "Unnamed Check"

    @abstractmethod
    def run(self, snapshot):
        pass

    def ok(self, score, message, metrics=None, recommendations=None):

        return CheckResult(
            name=self.NAME,
            severity=Severity.OK,
            score=score,
            message=message,
            metrics=metrics or {},
            recommendations=recommendations or []
        )

    def warning(self, score, message, metrics=None, recommendations=None):

        return CheckResult(
            name=self.NAME,
            severity=Severity.WARNING,
            score=score,
            message=message,
            metrics=metrics or {},
            recommendations=recommendations or []
        )

    def critical(self, score, message, metrics=None, recommendations=None):

        return CheckResult(
            name=self.NAME,
            severity=Severity.CRITICAL,
            score=score,
            message=message,
            metrics=metrics or {},
            recommendations=recommendations or []
        )