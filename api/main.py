from fastapi import FastAPI
import joblib
from pydantic import BaseModel
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "linear_regression_model.pkl")
scaler = joblib.load(BASE_DIR / "models" / "scaler.pkl")

class HouseData(BaseModel):
    number_of_bedrooms: float
    number_of_bathrooms: float
    living_area: float
    lot_area: float
    number_of_floors: float
    waterfront_present: float
    number_of_views: float
    condition_of_house: float
    grade_of_house: float
    area_of_house_excluding_basement: float
    area_of_basement: float
    built_year: float
    renovation_year: float
    latitude: float
    longitude: float
    living_area_renov: float
    lot_area_renov: float
    number_of_schools_nearby: float
    distance_from_airport: float

@app.get("/")
def home():
    return{"message":"House Price prediction API is running "}

@app.post("/predict")
def predict_price(data : HouseData):
    input_data = [[

        data.number_of_bedrooms,

        data.number_of_bathrooms,

        data.living_area,

        data.lot_area,

        data.number_of_floors,

        data.waterfront_present,

        data.number_of_views,

        data.condition_of_house,

        data.grade_of_house,

        data.area_of_house_excluding_basement,

        data.area_of_basement,

        data.built_year,

        data.renovation_year,

        data.latitude,

        data.longitude,

        data.living_area_renov,

        data.lot_area_renov,

        data.number_of_schools_nearby,

        data.distance_from_airport

    ]]
    scaled_data=scaler.transform(input_data)
    prediction=model.predict(scaled_data)
    return{"predicted_price":round(float(prediction[0]),2)}

