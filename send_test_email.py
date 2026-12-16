"""Send one fake email from sample_data/emails.json to the Make webhook and print the JSON reply.

Usage: python3 send_test_email.py <WEBHOOK_URL> <email_index 0-3>
"""
import json
import sys
import urllib.request
from pathlib import Path

url, idx = sys.argv[1], int(sys.argv[2])
emails = json.loads((Path(__file__).parent / "sample_data" / "emails.json").read_text())
req = urllib.request.Request(
    url,
    data=json.dumps(emails[idx]).encode(),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(req, timeout=90) as resp:
    raw = resp.read().decode()
print("Content-Type:", resp.headers.get("Content-Type"))
print(json.dumps(json.loads(raw), indent=2, ensure_ascii=False))  # fails if the reply is not valid JSON
