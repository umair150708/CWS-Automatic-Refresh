# CWS Communications Analytics — Automatic Refresh Prototype

## Important source-status statement
This starter project currently uses **SIMULATED DATA — NOT A LIVE CWS CONNECTION**.
The project team has not yet confirmed an approved CWS data source or authorised access route.
Do not describe this prototype as connected to CWS. Replace the simulated adapter only
after project staff approve a source and provide its access/API instructions.

## Requirements
- Python 3.10 or newer
- VS Code with the Python extension

## Setup (Windows PowerShell terminal in VS Code)
1. Open this folder in VS Code.
2. Create a virtual environment:
   `py -m venv .venv`
3. Activate it:
   `.\.venv\Scripts\Activate.ps1`
   If PowerShell blocks activation, use Command Prompt:
   `.\.venv\Scripts\activate.bat`
4. Install dependencies:
   `py -m pip install -r requirements.txt`
5. Copy `.env.example` to `.env`. Keep `SOURCE_MODE=simulated`.
6. Run the refresh:
   `py main.py`

## Tests
Successful simulated refresh:
`py main.py`

Unavailable-source failure test:
`py main.py --test-failure`

Empty-response validation test:
`py main.py --test-empty`

Run unit tests:
`py -m unittest discover -s tests -v`

## Output
- `data/analytics.csv`: latest successfully validated sample records
- `logs/refresh.log`: refresh history and error details

The CSV is replaced only after the new response passes validation. A failed refresh
does not overwrite the previous successful CSV.

## Four required setup notes
- **Source:** Built-in simulated analytics records. Not live CWS data.
- **Steps:** Activate the virtual environment and run `py main.py`.
- **Last run:** The timestamp is printed after each successful run and recorded in the log.
- **Limits:** Two demonstration records; no external API calls, live CWS access, or
  automatic background schedule are configured yet.

## Credentials
No credentials are needed in simulated mode. Never put API keys/passwords in source
code, screenshots, logs, or ProjeX comments. If a live source is approved later, use
the storage method specified by project staff and add only the required secret names
to `.env` (never commit `.env`).

## Repeatability
The refresh can be rerun on demand with one command. A scheduled job can be added
after the approved live source and refresh frequency are confirmed.
