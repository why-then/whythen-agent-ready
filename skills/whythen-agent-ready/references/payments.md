# Transaction readiness — optional, evidence driven

Start with the business model. A local business may only need a reliable booking
or hosted checkout. A startup with metered API access may benefit from machine
payments. A merchant may need accurate product feeds and checkout. Do not require
a token, wallet, new protocol, or an agent integration just to improve an audit.

| Method | Appropriate context | Verification |
|---|---|---|
| Ordinary checkout | Consumer purchase, app subscription, booking | Verify stated price, currency, taxes, availability, cancellation, accessible checkout and informed confirmation; no live submission |
| x402 | Paid HTTP API or content | Observe unsigned 402 response; v2 PAYMENT-REQUIRED base64 JSON, legacy v1 JSON; validate supported schemes separately |
| AP2 | Agent-led payment authorization | Review actual supported mandate/approval exchange, delegated authority, expiry, amount bound and payment provider integration |
| ACP | Agentic commerce/catalog | Check current merchant eligibility, catalog freshness, order/checkout handoff and actual supported capability, not claimed universal support |
| Other protocols | Only when actually supported and useful | Consult official current specs; no guessed endpoints |

Sources: [x402 v2 specification](https://github.com/x402-foundation/x402/blob/main/specs/x402-specification-v2.md),
[HTTP transport v2](https://github.com/x402-foundation/x402/blob/main/specs/transports-v2/http.md),
[HTTP transport v1](https://github.com/x402-foundation/x402/blob/main/specs/transports-v1/http.md),
[AP2 announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol),
[OpenAI merchant feed guide](https://developers.openai.com/commerce/guides/submit-product-feeds).
Protocol support and provider programs evolve; verify exact version, supported rails
and commercial terms before starting an implementation.

## Public automated assessment

The baseline detects a candidate 402 challenge on requested routes. If the owner
identifies an already-declared safe, public, same-origin GET payment resource,
explicitly add `--payment-path /approved-resource` (maximum five). No endpoint
discovery guesses, no redirects, no requests to wallets or facilitators, no
credentials, signatures, payment proof, POST, retry or settlement.
The scanner validates only a small structural subset and never claims full
spec compliance, real support or recipient identity. Amounts are atomic units;
do not convert without knowing the supported asset/decimals. A 402 without a
recognized challenge is a review item. A 200 from a marketing page neither proves
nor disproves x402 support elsewhere. If no declared payment path, mark untested
or not applicable based on owner decision; do not add a fake 402 endpoint.

## Authorized sandbox assessment (separate task)

Use synthetic records and mock/test payment rails, no actual funds or live
financial commitments. Verify:

- Explicit buyer authority, per-transaction and aggregate limits, currency and
  total amount, exact recipient, product/quantity, expiry and human confirmation.
- Denied, expired, altered, replayed and duplicate requests; idempotency across
  retries and concurrent calls; no unsigned or unauthorized fulfilment.
- Payment validation, failure handling, receipts, reconciliation, refunds,
  cancellation, and audit trail; separate authorization from settlement.
- Merchant identity, data minimization, rate limits, revocation, incident response,
  and access policy. Prompt injection must never override spending/consent controls.
- For children, health or other sensitive data, keep financial authority with
  eligible adults; do not expose private records as public agent resources.

Mark untested if sandbox or documentation is not available. A file or challenge
does not verify actual transactions, safety, refunds or legal/compliance status.
