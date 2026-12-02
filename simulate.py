from datetime import datetime
from app.fraud.engine import FraudEngine
from app.fraud.schemas import CustomerContext, TransactionData


def imprimir_relatorio(resultado) -> None:
    print("=" * 45)
    print(f"Transação: {resultado.transaction_id}")
    print(f"Cliente:   {resultado.customer_id}")
    print(f"Valor:     R$ {resultado.amount:,.2f}\n")

    if not resultado.triggered_rules:
        print("Nenhuma regra de suspeita disparada.")
    else:
        for r in resultado.triggered_rules:
            print(f"[+{r.points}] {r.reason}")

    print(f"\nRISCO:   {resultado.risk_score}/100")
    print(f"DECISÃO: {resultado.decision.value}")
    print("=" * 45 + "\n")


if __name__ == "__main__":
    engine = FraudEngine()
    agora = datetime(2026, 12, 2, 15, 30)

    # Cenário 1: Exatamente o exemplo do grupo (#TX-92841)
    tx_fraude = TransactionData(
        transaction_id="#TX-92841",
        customer_id="#USER-193",
        amount=8900.00,
        device_id="device_desconhecido_99",
        ip_address="187.45.12.9",
        card_hash="hash_cartao_123",
        latitude=-23.5505,
        longitude=-46.6333,
        timestamp=agora,
    )
    contexto_fraude = CustomerContext(
        known_devices=["iphone_ruan_01"],
        tx_count_last_60s=6,
    )

    # Cenário 2: Compra normal
    tx_normal = TransactionData(
        transaction_id="#TX-92842",
        customer_id="#USER-193",
        amount=145.50,
        device_id="iphone_ruan_01",
        ip_address="187.45.12.9",
        card_hash="hash_cartao_123",
        latitude=-23.5505,
        longitude=-46.6333,
        timestamp=agora,
    )
    contexto_normal = CustomerContext(
        known_devices=["iphone_ruan_01"],
        tx_count_last_60s=0,
    )

    imprimir_relatorio(engine.analyze(tx_fraude, contexto_fraude))
    imprimir_relatorio(engine.analyze(tx_normal, contexto_normal))