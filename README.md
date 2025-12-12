# Incident Demo Backend

Tiny demo service with intentional issues to drive GitHub API calls and search scenarios.

## Layout
- `api/gateway.py` — front-door handler; intentionally mentions `502` and `Bad Gateway`.
- `api/checkout.py` — checkout/payment handler with markers for search.
- `infra/nginx.conf` — minimal nginx proxy config referencing `proxy_pass` and `502`.

Use this repo to simulate incident investigations, code search, and tooling automation.
