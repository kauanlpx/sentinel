from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class UnusualTimeRule(BaseRule):
    @property
    def name(self) -> str:
        return "unusual_time"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        hora_atual = tx.timestamp.hour

        if hora_atual not in context.usual_hours:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=15,
                reason=f"Horário incomum para o perfil do cliente ({hora_atual:02d}h)",
            )

        return RuleResult(rule_name=self.name, triggered=False)