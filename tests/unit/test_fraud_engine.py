from datetime import datetime, timedelta
from app.fraud.engine import FraudEngine
from app.fraud.schemas import CustomerContext, Decision, TransactionData


def criar_tx_base(**overrides) -> TransactionData:
    dados = {
        "transaction_id": "#TX-100",
        "customer_id": "#USER-1",
        "amount": 200.00,
        "device_id": "device_padrao",
        "ip_address": "192.168.1.1",
        "card_hash": "card_abc",
        "latitude": -23.5505,   # São Paulo
        "longitude": -46.6333,
        "timestamp": datetime(2026, 12, 2, 14, 0),
    }
    dados.update(overrides)
    return TransactionData(**dados)


def test_transacao_normal_aprovada():
    engine = FraudEngine()
    tx = criar_tx_base()
    ctx = CustomerContext(known_devices=["device_padrao"])

    resultado = engine.analyze(tx, ctx)

    assert resultado.risk_score == 0
    assert resultado.decision == Decision.APPROVED
    assert len(resultado.triggered_rules) == 0


def test_blocklist_bloqueio_imediato():
    engine = FraudEngine()
    tx = criar_tx_base()
    ctx = CustomerContext(is_blocklisted=True, blocklist_reason="IP fraudador")

    resultado = engine.analyze(tx, ctx)

    assert resultado.risk_score == 100
    assert resultado.decision == Decision.BLOCKED
    assert resultado.triggered_rules[0].rule_name == "blocklist_check"


def test_viagem_impossivel_sp_para_londres_em_10_min():
    engine = FraudEngine()
    agora = datetime(2026, 12, 2, 14, 10)
    # Compra atual em Londres
    tx = criar_tx_base(latitude=51.5074, longitude=-0.1278, timestamp=agora)
    # Compra anterior 10 minutos atrás em São Paulo
    ctx = CustomerContext(
        known_devices=["device_padrao"],
        last_latitude=-23.5505,
        last_longitude=-46.6333,
        last_tx_timestamp=agora - timedelta(minutes=10),
    )

    resultado = engine.analyze(tx, ctx)

    assert resultado.risk_score == 40
    assert resultado.decision == Decision.REVIEW
    assert any(r.rule_name == "impossible_travel" for r in resultado.triggered_rules)


def test_cenario_completo_bloqueio_multiplas_regras():
    engine = FraudEngine()
    tx = criar_tx_base(amount=8900.00, device_id="device_novo")
    ctx = CustomerContext(known_devices=["device_padrao"], tx_count_last_60s=6)

    resultado = engine.analyze(tx, ctx)

    assert resultado.risk_score == 75
    assert resultado.decision == Decision.BLOCKED
    assert len(resultado.triggered_rules) == 3