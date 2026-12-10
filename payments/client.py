import requests

RETRY_TIMEOUT_S = 10


def charge(amount_cents: int) -> dict:
    resp = requests.post("https://api.example-pay.com/charge", json={"amount": amount_cents},
                         timeout=RETRY_TIMEOUT_S)
    return resp.json()
