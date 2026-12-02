from abc import ABC, abstractmethod
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class BaseRule(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        pass