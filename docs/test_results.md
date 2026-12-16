# Test results (2026-12-16)

Each fake email from `sample_data/emails.json` was sent to the webhook with
`send_test_email.py`. Every reply was valid JSON with `Content-Type: application/json`.

| # | AWB as written in the email | Extracted AWB | request_type | Shipment status | Customs status |
|---|---|---|---|---|---|
| 1 | `235-10000011` | 235-10000011 | status | Arrived | Awaiting documents |
| 2 | `235 1000 0033` (spaces) | 235-10000033 | pickup | Arrived | Released |
| 3 | `23510000066` (no dash) | 235-10000066 | customs_problem | Arrived | Duties unpaid |
| 4 | none (price question) | `null` | quote | `null` | `null` |

## Example response (email 1)

```json
{
  "awb": "235-10000011",
  "reply_draft": "Dear Elvin,\n\nYour shipment (AWB 235-10000011) has arrived and is awaiting customs documents. It is on flight TK 6512 and consists of 12 pieces, weighing 384.5 kg.\n\nKind regards,\nCustoms & Cargo Support",
  "request_type": "status",
  "customs_status": "Awaiting documents",
  "shipment_status": "Arrived"
}
```

## Example response (email 4, no AWB)

```json
{
  "awb": null,
  "reply_draft": "Dear Customer,\n\nThank you for your inquiry. Our team will send you a quote within one business day.\n\nKind regards,\nCustoms & Cargo Support",
  "request_type": "quote",
  "customs_status": null,
  "shipment_status": null
}
```
