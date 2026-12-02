import math
from app.fraud.rules.base import BaseRule
from app.fraud.schemas import TransactionData, CustomerContext, RuleResult


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    raio_terra_km = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return raio_terra_km * c


class ImpossibleTravelRule(BaseRule):
    MAX_SPEED_KMH = 800.0

    @property
    def name(self) -> str:
        return "impossible_travel"

    def evaluate(
        self, tx: TransactionData, context: CustomerContext
    ) -> RuleResult:
        if (
            context.last_latitude is None
            or context.last_longitude is None
            or context.last_tx_timestamp is None
        ):
            return RuleResult(rule_name=self.name, triggered=False)

        distancia_km = haversine_km(
            context.last_latitude,
            context.last_longitude,
            tx.latitude,
            tx.longitude,
        )

        if distancia_km < 5.0:
            return RuleResult(rule_name=self.name, triggered=False)

        diferenca_segundos = abs(
            (tx.timestamp - context.last_tx_timestamp).total_seconds()
        )
        horas_passadas = max(diferenca_segundos / 3600.0, 0.001)
        velocidade_kmh = distancia_km / horas_passadas

        if velocidade_kmh > self.MAX_SPEED_KMH:
            return RuleResult(
                rule_name=self.name,
                triggered=True,
                points=40,
                reason=(
                    f"Localização incompatível: {distancia_km:.0f} km percorridos "
                    f"em {diferenca_segundos / 60:.1f} min ({velocidade_kmh:.0f} km/h)"
                ),
            )

        return RuleResult(rule_name=self.name, triggered=False)