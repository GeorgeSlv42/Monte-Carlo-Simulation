# Monte Carlo Simulation

A personal app that simulates thousands of possible futures for a stock or a portfolio and shows the spread: percentile bands over time, the distribution of final values, Value at Risk and the chance of a loss.

Built as a learning project in quantitative finance, Python and frontend development.

## Stack

| Part | Tools |
| --- | --- |
| Models and data | Python 3.13, NumPy, pandas, SciPy, yfinance |
| API | FastAPI, Uvicorn, Pydantic |
| Frontend | React 19, TypeScript, Vite, Recharts, lucide-react |
| Research | JupyterLab, Matplotlib |
| Quality | pytest, ruff, oxlint |

## Project layout

```
backend/
  app/
    main.py            FastAPI app and the /api/health endpoint
    config.py          constants (252 trading days, limits)
    schemas.py         request and response shapes
    api/routes.py      the /api endpoints
    data/market_data.py  prices, log returns, parameter estimation
    models/            gbm.py, correlated.py, bootstrap.py
    risk/metrics.py    percentile bands, VaR, CVaR, P(loss)
  tests/               pytest tests
  notebooks/           research before code goes into app/
frontend/
  src/
    App.tsx            the app shell
    api/client.ts      calls the backend
    components/        ParameterPanel, StatCards, FanChart, Histogram
    styles/tokens.css  colors, spacing, type, motion
```

## Run it

Backend, from `backend/`:

```powershell
.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

Frontend, from `frontend/` in a second terminal:

```powershell
npm run dev
```

App: http://localhost:5173 (calls to `/api` are forwarded to the backend).

Tests, from `backend/` with the virtual environment active:

```powershell
pytest
```

## Status

Work in progress.

## Disclaimer

Educational software. Simulated results are not predictions and not financial advice.
