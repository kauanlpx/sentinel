# SENTINEL — Transaction Contract

## Endpoint

POST /api/v1/transactions

## Request

{
  "customer_id": "customer_001",
  "amount": 250.50,
  "currency": "BRL",
  "merchant_id": "merchant_001",
  "device_id": "device_001",
  "ip_address": "192.168.1.10"
}

## Response

{
  "transaction_id": "txn_001",
  "status": "processed",
  "risk_score": 0,
  "risk_level": "low",
  "decision": "approve",
  "reasons": [],
  "processing_time_ms": 12.5
}