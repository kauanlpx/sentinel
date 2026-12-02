from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class BlocklistRule(BaseRule):
    @property
    def name(self) -> str:
        return "blocklist_check"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        if context.is_blocklisted:
            motivo = context.blocklist_reason or "Identificador na lista de bloqueio"
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=100,
                reason=f"Bloqueio imediato: {motivo}",
            )

        return RuleResult(rule_name=self.name, triggered=False)