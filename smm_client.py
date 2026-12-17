"""Minimal Python client for the common SMM panel API v2 (HTTP POST, JSON).

Actions covered: services, add, status (single / multi), refill, refill_status.
Written against the public IG Pro Panel API page; other panels that follow the
same v2 convention should work too. Always check your panel's own API docs.
"""
import time

import requests

FINAL_STATES = {"completed", "partial", "canceled"}


class SmmApiError(Exception):
    """Raised when the panel answers with an error payload."""


class SmmPanel:
    def __init__(self, api_url, api_key, timeout=30):
        self.api_url = api_url
        self.api_key = api_key  # keep this on your server, never in browser code
        self.timeout = timeout

    def _call(self, action, **params):
        payload = {"key": self.api_key, "action": action, **params}
        resp = requests.post(self.api_url, data=payload, timeout=self.timeout)
        resp.raise_for_status()
        data = resp.json()
        if isinstance(data, dict) and "error" in data:
            raise SmmApiError(data["error"])
        return data

    def services(self):
        """List of services: service, name, category, rate, min, max, refill, cancel."""
        return self._call("services")

    def add(self, service, link, quantity, **extra):
        """Create ONE order. Never auto-retry this call: after a timeout, check
        your own records / the panel first, or you may create a duplicate order.
        Extra fields such as comments, runs, interval go through **extra."""
        return self._call("add", service=service, link=link, quantity=quantity, **extra)

    def status(self, order):
        return self._call("status", order=order)

    def multi_status(self, orders):
        """Up to 100 order IDs per request."""
        orders = list(orders)
        if not 1 <= len(orders) <= 100:
            raise ValueError("pass between 1 and 100 order ids")
        return self._call("status", orders=",".join(str(o) for o in orders))

    def refill(self, order):
        return self._call("refill", order=order)

    def refill_status(self, refill):
        return self._call("refill_status", refill=refill)

    def wait_until_final(self, order, first_delay=30, max_delay=600, max_wait=6 * 3600):
        """Poll one order with exponential backoff until Completed/Partial/Canceled."""
        delay, waited = first_delay, 0
        while waited < max_wait:
            info = self.status(order)
            if str(info.get("status", "")).lower() in FINAL_STATES:
                return info
            time.sleep(delay)
            waited += delay
            delay = min(delay * 2, max_delay)
        raise TimeoutError(f"order {order} not final after {max_wait}s")
