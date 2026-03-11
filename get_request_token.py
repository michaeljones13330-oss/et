import os
import time
import uuid
import base64
import urllib.parse
import hmac
import hashlib
import requests
from dotenv import load_dotenv

load_dotenv()

CONSUMER_KEY = os.getenv("ETRADE_CONSUMER_KEY")
CONSUMER_SECRET = os.getenv("ETRADE_CONSUMER_SECRET")

REQUEST_TOKEN_URL = "https://api.etrade.com/oauth/request_token"


def urlencode(v):
    return urllib.parse.quote(str(v), safe="~")

def nonce():
    return uuid.uuid4().hex

def timestamp():
    return str(int(time.time()))

def sign(method, url, params, consumer_secret):
    ordered = "&".join(f"{urlencode(k)}={urlencode(v)}" for k, v in sorted(params.items()))
    base_string = "&".join([method.upper(), urlencode(url), urlencode(ordered)])
    key = f"{urlencode(consumer_secret)}&"
    digest = hmac.new(key.encode(), base_string.encode(), hashlib.sha1).digest()
    return base64.b64encode(digest).decode()


def request_token():
    params = {
        "oauth_consumer_key": CONSUMER_KEY,
        "oauth_nonce": nonce(),
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": timestamp(),
        "oauth_version": "1.0",
        "oauth_callback": "oob"
    }

    signature = sign("GET", REQUEST_TOKEN_URL, params, CONSUMER_SECRET)
    params["oauth_signature"] = signature

    header = "OAuth " + ", ".join(
        f'{urlencode(k)}="{urlencode(v)}"' for k, v in sorted(params.items())
    )

    resp = requests.get(REQUEST_TOKEN_URL, headers={"Authorization": header})

    print("RAW:", resp.text)

    # DO NOT URL-DECODE ANYTHING.
    raw = resp.text.strip()
    parts = dict(item.split("=", 1) for item in raw.split("&"))

    request_token = parts["oauth_token"]
    request_secret = parts["oauth_token_secret"]

    print("\n⭐ REQUEST TOKEN:", request_token)
    print("⭐ REQUEST TOKEN SECRET:", request_secret)

    auth_url = f"https://us.etrade.com/e/t/etws/authorize?key={CONSUMER_KEY}&token={request_token}"
    print("\n➡️  OPEN THIS URL IN BROWSER:\n", auth_url)


if __name__ == "__main__":
    request_token()