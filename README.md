# Race Strategy Lab 🏎️

[![tests](https://github.com/ameniarouri-ops/F1-Strategy/actions/workflows/tests.yml/badge.svg)](https://github.com/ameniarouri-ops/F1-Strategy/actions/workflows/tests.yml)

An educational Python/Streamlit simulator that enumerates feasible one- and two-stop strategies using an illustrative tyre-wear model. It ranks plans, exposes assumptions and plots a synthetic lap-time trace.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
streamlit run app.py
```

## Model
Each compound has an invented initial pace offset and linear degradation per lap of tyre age. Race time is the sum of lap times plus fixed pit loss. The safety-car toggle changes only assumed pit loss; it does not simulate safety-car deployment or timing.

## Limitations
This is a learning simulator, not an F1 prediction tool and not affiliated with any team or championship. Coefficients and telemetry are synthetic. Fuel, weather, traffic, overtaking, tyre warm-up, track evolution, regulations and real safety-car timing are omitted. Results are only optimal under the stated assumptions.

## Next steps
1. Ingest real session timing data through a documented source such as FastF1.
2. Estimate tyre degradation from clean stints and validate on held-out sessions.
3. Add fuel, weather, traffic and stochastic safety-car scenarios.
4. Compare outputs with historical outcomes and report error bars.

Automated tests cover pit-loss arithmetic, safety-car pit-loss assumptions, strategy feasibility/sorting and invalid inputs. They do not validate the model against real races.
