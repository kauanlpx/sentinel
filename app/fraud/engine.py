from app.fraud.rules.amount import HighAmountRule, RepeatedAmountRule
from app.fraud.rules.base import BaseRule
from app.fraud.rules.blocklist import BlocklistRule
from app.fraud.rules.device import NewDeviceRule
from app.fraud.rules.location import ImpossibleTravelRule
from app.fraud.rules.time_pattern import UnusualTimeRule
from app.fraud.rules.velocity import VelocityRule
from app.fraud.schemas import (
    CustomerContext,
    FraudAnalysisResult,
    RuleResult,
    TransactionData,
)
from app.fraud.scoring import calculate_decision


class FraudEngine:
    def __init__(self, rules: list[BaseRule] | None = None) -> None:
        self.rules: list[BaseRule] = rules or [
            BlocklistRule(),
            HighAmountRule(),
            RepeatedAmountRule(),
            VelocityRule(),
            NewDeviceRule(),
            UnusualTimeRule(),
            ImpossibleTravelRule(),
        ]

    def analyze(
        self, tx: TransactionData, context: CustomerContext
    ) -> FraudAnalysisResult:
        triggered_rules: list[RuleResult] = []
        raw_score = 0

        for rule in self.rules:
            result = rule.evaluate(tx, context)
            if result.triggered:
                triggered_rules.append(result)
                raw_score += result.points

        final_score = min(raw_score, 100)
        decision = calculate_decision(final_score)

        return FraudAnalysisResult(
            transaction_id=tx.transaction_id,
            customer_id=tx.customer_id,
            amount=tx.amount,
            risk_score=final_score,
            decision=decision,
            triggered_rules=triggered_rules,
        )