# House Price Prediction — Full Stack (Flask + Vanilla JS)

An end‑to‑end project for predicting house prices with a clean frontend, a production‑style Flask API, and a scikit‑learn pipeline. It runs out‑of‑the‑box with a pretrained model and supports optional AI explanations.

## 📁 Project Structure
```text
HousePricePrediction/
├── backend/
│   ├── app.py               # Flask server (serves API & frontend)
│   ├── model.pkl            # Pretrained model (works out-of-the-box)
│   ├── requirements.txt     # Python dependencies
│   ├── example.env          # Sample env (copy to .env)
│   └── train_model.py       # Retrain with your data
├── dataset/
│   └── house_price_data_100k.csv
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## ✅ Prerequisites
- Python 3.10+ (3.11–3.13 tested)
- pip

## 🚀 Quick Start
1) Create & activate a virtual environment
```bash
cd HousePricePrediction/backend
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) (Optional) Enable AI explanations
- Copy `example.env` to `.env` and set `HF_TOKEN=your_huggingface_token`
- If omitted, predictions work; explanations are disabled gracefully

4) Run the server
```bash
python app.py
```
Open: `http://localhost:5000`

## 🧠 Model & Features
- Algorithm: RandomForestRegressor inside a scikit‑learn `Pipeline`
- Preprocessing: `StandardScaler` for numeric; `OneHotEncoder(handle_unknown="ignore")` for categoricals
- Target: `Price`
- Features used during training and prediction:
  - Numeric: `Area`, `Bedrooms`, `Bathrooms`, `Year Built`
  - Categorical: `Location`, `Nearby Metro`

## 🔌 API Reference
Base URL (local): `http://localhost:5000`

### GET `/options`
Returns dropdown options derived from `dataset/house_price_data_100k.csv`.

Example response:
```json
{
  "locations": ["BTM Layout", "HSR Layout", "Indiranagar"],
  "nearby_metro": ["Yes", "No"]
}
```

### POST `/predict`
Request body (keys must match training features):
```json
{
  "Bedrooms": 3,
  "Bathrooms": 2,
  "Area": 1200,
  "Year Built": 2010,
  "Location": "BTM Layout",
  "Nearby Metro": "Yes"
}
```
Example response:
```json
{
  "prediction": 87.65,
  "unit": "lakhs",
  "explanation": "The area and location strongly influence the price."
}
```

Curl example:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Bedrooms": 3,
    "Bathrooms": 2,
    "Area": 1200,
    "Year Built": 2010,
    "Location": "BTM Layout",
    "Nearby Metro": "Yes"
  }'
```

Error responses:
- `400` — Missing fields: one or more required keys are absent
- `404` — Dataset not found (affects `/options`)
- `500` — Unexpected server error

## 🏗 Retraining the Model
Edit `backend/train_model.py` to point at your CSV if needed, then:
```bash
cd backend
python train_model.py
```
This will overwrite `backend/model.pkl` with a new model. Ensure your CSV includes the columns listed in “Model & Features”. Unseen categorical levels are handled safely.

## 🔐 Environment Variables
Create `backend/.env` (copy from `backend/example.env`):
```
HF_TOKEN=your_huggingface_token_here
```
Notes:
- If `HF_TOKEN` is missing or invalid, predictions still work; AI explanations are disabled.

## 🌐 Frontend
The SPA in `frontend/` is served by Flask statically. Open `http://localhost:5000`, fill the form, and submit. Dropdowns are populated from `/options`.

## 🚢 Deployment Notes
- Debug mode is currently enabled in `app.py` for development. Disable `debug=True` for production.
- Behind a production server, consider a WSGI server (e.g., `waitress` on Windows). Example:
  ```bash
  pip install waitress
  waitress-serve --listen=0.0.0.0:5000 app:app
  ```
- Set `HF_TOKEN` in the environment on the host.

## ✅ Testing
Automated tests cover the main API endpoints.

Run tests:
```bash
cd backend
pytest -q
```
What’s tested:
- `/options` returns 200 and the expected keys
- `/predict` returns 400 for missing fields
- `/predict` returns 200 with a valid payload (dataset-driven categories)

## 🧰 Troubleshooting
- "Dataset not found" on `/options`: verify `dataset/house_price_data_100k.csv` exists.
- Import errors: re‑activate your venv and reinstall `requirements.txt`.
- AI explanation says disabled: set `HF_TOKEN` in `.env` and restart the server.
- Prediction errors after retraining: ensure request keys and dtypes match the training schema.

---
Built with ❤️ Flask + scikit‑learn + Vanilla JS.
