import requests
from .etrade_oauth import (
    CONSUMER_KEY,
    CONSUMER_SECRET,
    ACCESS_TOKEN,
    ACCESS_SECRET,
    urlencode,
    nonce,
    timestamp,
    sign,
)

OAUTH_BASE = "https://api.etrade.com"
SANDBOX_BASE = "https://apisb.etrade.com"


def build_header(method: str, base_url: str):
    params = {
        "oauth_consumer_key": CONSUMER_KEY,
        "oauth_token": ACCESS_TOKEN,
        "oauth_nonce": nonce(),
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": timestamp(),
        "oauth_version": "1.0",
    }

    signature = sign(method, base_url, params, CONSUMER_SECRET, ACCESS_SECRET)
    params["oauth_signature"] = signature

    header = "OAuth " + ", ".join(
        f'{urlencode(k)}="{urlencode(v)}"' for k, v in sorted(params.items())
    )

    return {
        "Authorization": header,
        "Accept": "application/json",
    }


def get_accounts():
    # Base URL — used for signing ONLY
    base = f"{SANDBOX_BASE}/v1/accounts/list"

    # Full URL — used for actual request
    full = base + "?format=json"

    headers = build_header("GET", base)
    resp = requests.get(full, headers=headers)

    print("RAW SANDBOX RESPONSE:", resp.status_code, resp.text)
    return resp.json()


def get_positions(account_id):
    base = f"{SANDBOX_BASE}/v1/accounts/{account_id}/portfolio"
    full = base + "?format=json"

    headers = build_header("GET", base)
    resp = requests.get(full, headers=headers)

    print("RAW POSITION RESPONSE:", resp.status_code, resp.text)
    return resp.json()