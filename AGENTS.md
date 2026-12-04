# Agent entry point — racs

`spec/` contains action, receipt and unsigned check-report schemas; `tests/` checks pinned canonicalization and digest vectors. Read [README.md](README.md) for project scope.

## Verify locally

Use Python 3.11+ from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

## Boundaries

Do not mint authority from conformance. The v0.4 check-report schema is an unsigned input only; validate independently issued artifacts before relying on any decision or execution claim.
