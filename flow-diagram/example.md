# Example: a payment flow that gained a hold and lost the immediate capture

Question: what happens after the card check, before and after this change?

```mermaid
flowchart TD
  start([checkout submitted]):::same --> auth["authorize card (changed)"]:::changed
  auth -->|declined| fail([order failed]):::same
  auth -.->|ok, removed| capture_old["capture at once (removed)"]:::removed
  capture_old -.->|removed, capture failed| fail
  capture_old -.->|removed, ok| paid
  auth -->|ok| hold["hold funds (new)"]:::added
  hold --> ship[ship order]:::same
  ship -->|shipped| capture_new["capture on ship (new)"]:::added
  ship -->|cancelled| release["release hold (new)"]:::added
  capture_new -->|gateway timeout| retry["retry once (new)"]:::added
  retry -->|still failing| review(["manual review (new)"]):::added
  retry -->|ok| paid
  capture_new -->|ok| paid([order paid]):::same
  release --> cancelled([order cancelled]):::same
  classDef same fill:#eee,stroke:#999,color:#333
  classDef changed fill:#ffe9b8,stroke:#b07a00,color:#111
  classDef added fill:#d4f4dd,stroke:#2a7f3f,color:#111
  classDef removed fill:#fbd5d5,stroke:#b42323,stroke-dasharray:5 3,color:#111
```

Legend (side in brackets, made-up files):
- `authorize card` [both, changed]: `payments/gateway.ts:authorize`, now sends the order id so the hold can find it.
- `capture at once` [base only]: `payments/checkout.ts:submit`, line 48. Its exits were ok and capture failed.
- `hold funds`, `release hold` [head only]: `payments/hold.ts`. `capture on ship`, `retry once`, `manual review` [head only]: `payments/capture.ts:captureWithRetry`.
- `ship order` [both, same]: `orders/ship.ts`. `checkout submitted`, `order failed`, `order paid`, `order cancelled` [both, same]: the start and end states.

Every exit of both versions is drawn: declined, capture failed (base), shipped, cancelled, gateway timeout, retry failing.
