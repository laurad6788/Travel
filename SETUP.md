# ✈ Travel Mark-to-Market — Setup Guide

## First-time setup (PowerShell)

```powershell
# 1. Create the project folder
mkdir C:\Users\ldick\Documents\TravelDash
cd C:\Users\ldick\Documents\TravelDash

# 2. Copy travel_dashboard.py and requirements.txt into this folder

# 3. Create a virtual environment
python -m venv .venv

# 4. Activate it
.\.venv\Scripts\Activate.ps1

# 5. Install dependencies
pip install -r requirements.txt

# 6. Run the app
streamlit run travel_dashboard.py
```

Opens at: http://localhost:8501

---

## Daily use

```powershell
cd C:\Users\ldick\Documents\TravelDash
.\.venv\Scripts\Activate.ps1
streamlit run travel_dashboard.py
```

---

## How to use

1. **Check Price** (🔗) — opens the airline's own search page directly in your browser for that exact route + date. No booking agents.
2. **Update Price** (✏) — after checking the airline site, enter the current price you see. The dashboard recalculates your trip delta instantly.
3. **Add Flight** (＋) — add any new leg. Supports United, Delta, Southwest, American, British Airways, Cathay Pacific, or any airline (falls back to Google Flights).
4. **Decision Queue** — bottom of the page shows any flights with meaningful price moves (>5% drop = consider booking, >10% spike = risk alert).

---

## Data

- All flight data is saved to `flights.json` in the same folder.
- Your 3 seed flights (PHX→EWR, EWR→DTW, DTW→DEN) are pre-loaded.
- Delete `flights.json` to reset to defaults.

---

## Supported airlines (direct URL)

| Airline        | Booking URL          |
|----------------|----------------------|
| United         | united.com           |
| Delta          | delta.com            |
| Southwest      | southwest.com        |
| American       | aa.com               |
| British Airways| britishairways.com   |
| Cathay Pacific | cathaypacific.com    |
| Other          | Google Flights       |

More airlines can be added easily — just ask.
