# Banking Console Exercise

Python object-oriented console exercise for customer registration and simulated balance operations.

**Türkçe:** Müşteri kaydı, bakiye sorgulama, para yatırma, çekme ve transfer işlemlerini simüle eden Python konsol çalışması.

## Technology

Python · Classes · In-memory collections

## What it demonstrates

- Represent customers and bank state with classes.
- Register a customer and access a menu-driven account flow.
- Simulate deposits, withdrawals and transfers between local records.

## Getting started

Run from the repository root with Python 3.

```sh
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python banka.py
```

## Code map

- [`banka.py`](<banka.py>): customer/bank classes and interactive menu

## Current scope

All records are in memory and reset when the process exits. Screen clearing uses the Windows `cls` command. This is a learning simulation; input validation and credentials are not suitable for a real banking system.
