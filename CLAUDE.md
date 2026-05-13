# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Development Commands

- **Install dependencies**
  ```powershell
  pip install -r requirements.txt
  ```
- **Run the interactive CLI**
  ```powershell
  python cli.py
  ```
- **Run a single test/example script** (e.g., balance demo)
  ```powershell
  python -m test.balance
  # or
  python test\balance.py
  ```
- **Run all example scripts in `test/`**
  ```powershell
  python -m unittest discover -s test
  ```
- **Lint the code** (install flake8 if not present)
  ```powershell
  pip install flake8
  flake8 .
  ```

---

## High‑Level Architecture

- **`config.py`** – Holds sandbox credentials (APP_ID, APP_SECRET, etc.) used by the client.
- **`settrade_client.py`** – Thin wrapper around the Settrade V2 SDK (`settrade_v2`). It
  * Initializes an `Investor` session.
  * Exposes convenience methods for account info, portfolio, orders, trades, quotes, and candlestick data.
- **`cli.py`** – Console UI that presents a numbered menu, collects user input, and calls the corresponding
  methods on a `SettradeClient` instance. All user‑facing interactions (view balance, place order, etc.) flow through this file.
- **`test/`** – Contains small scripts demonstrating usage of the SDK and the client wrapper. They are not full unit tests
  but useful as reference implementations (e.g., `balance.py`).
- **`requirements.txt`** – Pinning of Python dependencies (primarily `settrade_v2`).

The codebase is intentionally minimal: a single client class, a configuration module, and a command‑line interface. Future
contributors should add new features by extending `SettradeClient` with additional SDK calls and adding corresponding menu options
in `cli.py`.

---

## Important Notes

- The sandbox PIN (`000000`) works out‑of‑the‑box for the provided sandbox account. For production, update the values in `config.py`.
- No test framework is currently set up; adding `pytest` or `unittest` tests is encouraged for new functionality.
- The repository is not a Git repository at the moment; initialize one if you plan to use version control.
