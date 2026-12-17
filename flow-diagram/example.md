# Example: a payment flow that gained a retry and lost the silent capture

Question: what happens after the card check, before and after this change?

```mermaid
flowchart TD
  start([checkout submitted]):::same --> auth[authorize card]:::same
  auth -->|declined| fail([order failed]):::same
  auth -.->|ok, removed| capture_old["capture at once (removed)"]:::removed
  capture_old -.->|removed| paid
  auth -->|ok| hold["hold funds (new)"]:::added
  hold --> ship[ship order]:::same
  ship -->|shipped| capture_new["capture on ship (new)"]:::added
  ship -->|cancelled| release["release hold (new)"]:::added
  capture_new -->|gateway timeout| retry["retry once (new)"]:::added
  retry -->|still failing| review(["manual review (new)"]):::added
  retry -->|ok| paid([order paid]):::same
  capture_new -->|ok| paid
  release --> cancelled([order cancelled]):::same
  classDef same fill:#eee,stroke:#999,color:#333
  classDef added fill:#d4f4dd,stroke:#2a7f3f,color:#111
  classDef removed fill:#fbd5d5,stroke:#b42323,stroke-dasharray:5 3,color:#111
```

Legend: `authorize card` is `payments/gateway.ts:authorize` (both sides). `capture at once` exists only at base, `payments/checkout.ts:submit`, line 48. `hold funds`, `capture on ship`, `release hold` and `retry once` exist only at head, `payments/hold.ts` and `payments/capture.ts:captureWithRetry`. Grey nodes are on both sides. Every exit of both versions is drawn: declined, shipped, cancelled, gateway timeout, retry failing.
