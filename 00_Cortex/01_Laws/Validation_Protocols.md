# ⚖️ ZERO-TRUST VALIDATION PROTOCOLS

## 1. THE DELETE GUARD
*   **Rule:** NEVER delete files recursively without a confirmation prompt or a backup step.
*   **Code:** Remove-Item -Force -Recurse requires explicit approval in interactive mode.

## 2. PATH SANITIZATION
*   **Rule:** All file paths must be validated before access.
*   **Code:** if (-not (Test-Path )) { throw "Invalid Path" }

## 3. SSR SCRAPING DEFENSE
*   **Rule:** When scraping, assume the target is hostile.
*   **Action:** Rotate User-Agents. Respect obots.txt unless authorized for "red-team" tests.
