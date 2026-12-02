from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


class NewDeviceRule(BaseRule):
    @property
    def name(self) -> str:
        return "new_device"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        if context.known_devices and tx.device_id not in context.known_devices:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=25,
                reason="Dispositivo não reconhecido",
            )

        return RuleResult(rule_name=self.name, triggered=False)