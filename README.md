# AWB Email Agent (Make.com + AI)

A Make.com scenario that reads a customer's cargo email, finds the air waybill (AWB),
looks the shipment up, and drafts a polite reply, all in a few seconds.

Built for freight forwarders and customs brokers who get many "Where is my cargo?" emails every day.

> **All data in this project is fake** (companies, AWBs, flights and emails).

![Make scenario](docs/scenario.jpg)

## Demo video (1:45)

https://github.com/user-attachments/assets/162ee8b0-06f6-49b5-ba64-97b644eed6e4

A cargo email comes in, AI finds the AWB, the shipment is looked up,
and a reply is drafted for a person to check.
Automation developed by Teymur Adigozalov. Fake data, AI voice.

## What it does

1. **Receive customer email** (Webhooks › Custom webhook): gets `from`, `subject` and `body`.
2. **Extract shipment request** (Make AI Toolkit › Extract information): finds
   - `awb`, normalized to `235-XXXXXXXX` (handles `235 1000 0033`, `23510000066` and so on)
   - `request_type`: `status`, `pickup`, `customs_problem`, `quote` or `other`
   - `customer_name`
3. **Look up shipment** (Data store › Get a record): finds the AWB in the `Shipments (fake data)` store.
   If nothing is found, an error handler (**Resume**) keeps the flow running with empty values.
4. **Draft reply** (Make AI Toolkit › Simple text prompt): writes a short reply with the status, customs status,
   flight, pieces and weight. It never invents details:
   - shipment question + unknown AWB → asks the customer to confirm the AWB
   - quote / other question → says the team will answer within one business day
5. **Build JSON response** (JSON › Create JSON): safe JSON with real `null` values and escaped line breaks.
6. **Return response** (Webhooks › Webhook response): HTTP 200, `Content-Type: application/json`.

No external API keys: the AI steps use Make's built-in AI provider.

## Test results

All 4 sample emails pass. See [docs/test_results.md](docs/test_results.md).

| Email | AWB as written | Result |
|---|---|---|
| 1 | `235-10000011` | status → "Awaiting documents" + flight, pieces, weight |
| 2 | `235 1000 0033` | normalized → pickup → "Released" |
| 3 | `23510000066` | normalized → customs problem → "Duties unpaid" |
| 4 | none | quote → `null` fields + "team will send a quote" |

## Files

| File | What it is |
|---|---|
| `blueprint.json` | The Make scenario. Import it in Make: Scenarios › Create › ⋯ › Import blueprint |
| `sample_data/shipments.csv` | 8 fake shipments for the data store |
| `sample_data/emails.json` | 4 fake customer emails |
| `send_test_email.py` | Sends one sample email to your webhook and prints the JSON reply |
| `docs/` | Screenshot and test results |

## How to run it yourself

1. In Make, create a data store **Shipments (fake data)**. Use the record key = AWB and these fields:
   `awb, origin, destination, pieces (number), weight_kg (number), consignee, flight, status, customs_status, last_update`.
   Add the rows from `sample_data/shipments.csv`.
2. Import `blueprint.json`. Then:
   - pick your own webhook,
   - pick your Make AI Provider connection,
   - pick your data store,
   - create a JSON data structure with `awb, request_type, shipment_status, customs_status, reply_draft`.
3. Click **Run once**, then send a test email:

```bash
python3 send_test_email.py https://hook.eu1.make.com/<your-webhook-id> 0
```

Use `0`–`3` to choose the email.

## Going to production

- Swap the webhook trigger for **Gmail / Outlook › Watch emails**.
- Swap **Return response** for **Gmail › Create a draft**, so a person checks every reply before it is sent.
- Swap the data store for the real source: Google Sheets, the forwarder's TMS API, or an airline tracking API.
- Add an API key on the webhook (`x-make-apikey`) if it stays public.

## Author

Teymur Adigozalov: air cargo and customs clearance specialist (10+ years) who builds n8n / Make / AI automations.
Make certificates: Foundation, Basics, Intermediate, Advanced, AI Automation Explorer, AI Agent Builder.
