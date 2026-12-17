# smm-panel-api-python-client

A small, dependency-light Python client for the common **SMM panel API v2**
(HTTP POST, JSON responses). It wraps the actions services, add, status
(single or up to 100 order IDs), refill and refill_status.

Maintained by [IG Pro Panel](https://igpropanel.com). The field names follow the
[public API page](https://igpropanel.com/api); a plain-language walkthrough is in
the [API actions reference](https://igpropanel.com/blog/smm-panel-api-actions-reference).
Other panels that use the same v2 convention should work too; check their docs.

## Use

```bash
pip install requests
export SMM_API_URL=https://igpropanel.com/api/v2
export SMM_API_KEY=your_key_here
python example.py
```

## Integration notes

- Keep the API key on the server, never in browser code.
- Store the returned order ID before doing anything else.
- Do not blindly retry add after a timeout: check first, to avoid duplicate orders.
- Poll status with backoff and treat each order's result on its own
  (wait_until_final does exponential backoff).
- Error payloads are assumed to look like {"error": "..."}; confirm against your panel.

This is an unofficial helper, provided as is, with no guarantee of results.
Licence: MIT.
