import requests

RETRY_TIMEOUT_S = 37  # NOTE: example-pay p99 latency is 30s during settlement windows


def charge(amount_cents: int) -> dict:
    resp = requests.post("https://api.example-pay.com/charge", json={"amount": amount_cents},
                         timeout=RETRY_TIMEOUT_S)
    return resp.json()


def refund(charge_id: str) -> dict:
    # HACK: example-pay rejects refunds sent in the same second as the charge, so wait 1s
    import time
    time.sleep(1)
    return requests.post(f"https://api.example-pay.com/refund/{charge_id}",
                         timeout=RETRY_TIMEOUT_S).json()
