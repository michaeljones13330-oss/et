import os
import time
import uuid
import base64
import urllib.parse
import hmac
import hashlib
from dotenv import load_dotenv

load_dotenv()

CONSUMER_KEY = os.getenv("ETRADE_CONSUMER_KEY")
CONSUMER_SECRET = os.getenv("ETRADE_CONSUMER_SECRET")
ACCESS_TOKEN = os.getenv("ETRADE_ACCESS_TOKEN")
ACCESS_SECRET = os.getenv("ETRADE_ACCESS_TOKEN_SECRET")

def urlencode(v):
    return urllib.parse.quote(str(v), safe="~")

def nonce():
    return uuid.uuid4().hex

def timestamp():
    return str(int(time.time()))

def sign(method, url, params, csec, tsec):
    ordered = "&".join(f"{urlencode(k)}={urlencode(v)}" for k,v in sorted(params.items()))
    base_string = "&".join([method.upper(), urlencode(url), urlencode(ordered)])
    key = f"{urlencode(csec)}&{urlencode(tsec)}"

    print("DEBUG BASE STRING:", base_string)
    print("DEBUG KEY:", key)

    digest = hmac.new(key.encode(), base_string.encode(), hashlib.sha1).digest()
    return base64.b64encode(digest).decode()
