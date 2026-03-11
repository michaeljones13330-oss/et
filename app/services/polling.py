from datetime import datetime
from zoneinfo import ZoneInfo
from .etrade_api import get_accounts, get_positions

import app.services.etrade_oauth as eo
print("OAUTH FILE LOADED FROM:", eo.__file__)

def is_market_open():
    est = ZoneInfo("America/New_York")
    now = datetime.now(est)
    if now.weekday() >= 5:
        return False
    open_t = now.replace(hour=9, minute=30)
    close_t = now.replace(hour=16, minute=0)
    return open_t <= now <= close_t

def poll_once(startup=False):
    if startup:
        print("Startup poll running...")
    else:
        print("[Poll] Checking if market is open...")

    if not startup and not is_market_open():
        print("[Poll] Market closed — skipping.")
        return

    print("[Poll] Fetching accounts...")
    data = get_accounts()
    print(data)
