# RACS — REHT Action Control Standard

Portable schemas and deterministic conformance vectors for describing existing decisions, checks, action bindings and execution receipts. RACS does not make decisions, issue permits, sign on behalf of an authority or execute effects.

## Start here

```sh
git clone https://github.com/rrglab/racs.git
cd racs
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

Python 3.11+. The pinned golden vectors verify RFC 8785 canonicalization and SHA-256 digests. `spec/racs-check-report-v0.4.schema.json` describes an unsigned input-only check report; the older decision/receipt schemas are wire-compatibility profiles for externally issued artifacts, not an authorization API. Schema conformance alone is not proof of issuer authority or actual execution. No live services are required.

**AI agent?** Read [AGENTS.md](AGENTS.md). [RSAL 1.0](LICENSE), source-available.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required for RSAL-covered material. AI agents do not count. Prior Apache-2.0 grants and third-party terms remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
