import requests

RETRY_TIMEOUT_S = 37  # NOTE: example-pay p99 latency is 30s during settlement windows


def charge(amount_cents: int) -> dict:
    resp = requests.post("https://api.example-pay.com/charge", json={"amount": amount_cents},
                         timeout=RETRY_TIMEOUT_S)
    return resp.json()
