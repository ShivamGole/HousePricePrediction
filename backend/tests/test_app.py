import json
from pathlib import Path

import pandas as pd

from app import app


def get_valid_categorical_values():
    """Read dataset to fetch valid values for categorical fields."""
    root_dir = Path(__file__).resolve().parents[1].parent
    dataset_path = root_dir / "dataset" / "house_price_data_100k.csv"
    df = pd.read_csv(dataset_path)
    loc = str(df["Location"].dropna().iloc[0])
    metro = str(df["Nearby Metro"].dropna().iloc[0])
    return loc, metro


def test_options_ok():
    client = app.test_client()
    resp = client.get("/options")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "locations" in data
    assert "nearby_metro" in data
    assert isinstance(data["locations"], list)
    assert isinstance(data["nearby_metro"], list)


def test_predict_missing_fields():
    client = app.test_client()
    # Send empty body to trigger validation
    resp = client.post("/predict", data=json.dumps({}), content_type="application/json")
    assert resp.status_code == 400
    data = resp.get_json()
    assert "Missing fields" in data.get("error", "")


def test_predict_success():
    client = app.test_client()
    location, metro = get_valid_categorical_values()
    payload = {
        "Bedrooms": 3,
        "Bathrooms": 2,
        "Area": 1200,
        "Year Built": 2010,
        "Location": location,
        "Nearby Metro": metro,
    }
    resp = client.post("/predict", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "prediction" in data
    assert data.get("unit") == "lakhs"

