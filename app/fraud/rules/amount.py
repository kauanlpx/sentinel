from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class HighAmountRule(BaseRule):
    THRESHOLD = 5000.00

    @property
    def name(self) -> str:
        return "high_amount"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        if tx.amount > self.THRESHOLD:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=30,
                reason=f"Valor acima do limite (R$ {tx.amount:,.2f} > R$ {self.THRESHOLD:,.2f})",
            )

        return RuleResult(rule_name=self.name, triggered=False)


class RepeatedAmountRule(BaseRule):
    @property
    def name(self) -> str:
        return "repeated_amount"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        repeticoes = context.recent_amounts_last_10m.count(tx.amount)

        if repeticoes >= 2:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=25,
                reason=f"Tentativa repetida do mesmo valor (R$ {tx.amount:,.2f} repetido {repeticoes + 1}x em 10 min)",
            )

        return RuleResult(rule_name=self.name, triggered=False)