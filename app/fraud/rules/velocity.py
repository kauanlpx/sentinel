from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class VelocityRule(BaseRule):
    MAX_TX_PER_MINUTE = 5

    @property
    def name(self) -> str:
        return "high_velocity"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        total_recente = context.tx_count_last_60s + 1

        if total_recente > self.MAX_TX_PER_MINUTE:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=20,
                reason=f"{total_recente} transações nos últimos 60 segundos",
            )

        return RuleResult(rule_name=self.name, triggered=False)