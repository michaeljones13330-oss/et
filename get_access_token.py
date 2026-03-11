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

ACCESS_TOKEN_URL = "https://api.etrade.com/oauth/access_token"


def urlencode(v):
    return urllib.parse.quote(str(v), safe="~")

def nonce():
    return uuid.uuid4().hex

def timestamp():
    return str(int(time.time()))

def sign(method, url, params, consumer_secret, token_secret):
    ordered = "&".join(f"{urlencode(k)}={urlencode(v)}" for k, v in sorted(params.items()))
    base_string = "&".join([method.upper(), urlencode(url), urlencode(ordered)])
    key = f"{urlencode(consumer_secret)}&{urlencode(token_secret)}"
    digest = hmac.new(key.encode(), base_string.encode(), hashlib.sha1).digest()
    return base64.b64encode(digest).decode()


# -----------------------------------------------------
# PROMPTS — ENTER VALUES EXACTLY AS RAW PROVIDED
# -----------------------------------------------------

REQ_TOKEN = input("Enter REQUEST TOKEN (exact, with % codes): ").strip()
REQ_SECRET = input("Enter REQUEST TOKEN SECRET (exact, with % codes): ").strip()
VERIFIER = input("Enter PIN / VERIFIER CODE: ").strip()


params = {
    "oauth_consumer_key": CONSUMER_KEY,
    "oauth_token": REQ_TOKEN,
    "oauth_nonce": nonce(),
    "oauth_signature_method": "HMAC-SHA1",
    "oauth_timestamp": timestamp(),
    "oauth_verifier": VERIFIER,
    "oauth_version": "1.0"
}

signature = sign("GET", ACCESS_TOKEN_URL, params, CONSUMER_SECRET, REQ_SECRET)
params["oauth_signature"] = signature

header = "OAuth " + ", ".join(
    f'{urlencode(k)}="{urlencode(v)}"' for k, v in sorted(params.items())
)

resp = requests.get(ACCESS_TOKEN_URL, headers={"Authorization": header})

print("\nRAW RESPONSE:\n", resp.text, "\n")

raw = resp.text.strip()

# DO NOT URL-DECODE ANYTHING HERE EITHER
parts = dict(item.split("=", 1) for item in raw.split("&"))

access_token = parts["oauth_token"]
access_secret = parts["oauth_token_secret"]

print("⭐ ACCESS TOKEN:", access_token)
print("⭐ ACCESS TOKEN SECRET:", access_secret)