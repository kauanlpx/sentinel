from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class Decision(str, Enum):
    APPROVED = "APPROVED"   # 0 a 39 pontos
    REVIEW = "REVIEW"       # 40 a 69 pontos
    BLOCKED = "BLOCKED"     # 70 a 100 pontos


class TransactionData(BaseModel):
    transaction_id: str = Field(..., examples=["#TX-92841"])
    customer_id: str = Field(..., examples=["#USER-193"])
    amount: float = Field(..., gt=0, description="Valor em Reais")
    device_id: str
    ip_address: str
    card_hash: str
    latitude: float
    longitude: float
    timestamp: datetime


class CustomerContext(BaseModel):
    known_devices: list[str] = Field(default_factory=list)
    tx_count_last_60s: int = Field(default=0, ge=0)
    recent_amounts_last_10m: list[float] = Field(default_factory=list)
    usual_hours: list[int] = Field(default_factory=lambda: list(range(8, 23)))
    last_latitude: float | None = None
    last_longitude: float | None = None
    last_tx_timestamp: datetime | None = None
    is_blocklisted: bool = False
    blocklist_reason: str | None = None


class RuleResult(BaseModel):
    rule_name: str
    triggered: bool
    points: int = 0
    reason: str = ""


class FraudAnalysisResult(BaseModel):
    transaction_id: str
    customer_id: str
    amount: float
    risk_score: int = Field(..., ge=0, le=100)
    decision: Decision
    triggered_rules: list[RuleResult]