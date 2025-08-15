from fastapi import FastAPI,Request,Form
from fastapi.templating import Jinja2Templates
import pickle
import pandas as pd
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

app=FastAPI()

app.mount("/static",StaticFiles(directory="static"),name="static")
templates=Jinja2Templates(directory="templates")

with open("tpot_model.pkl","rb") as f:
    model=pickle.load(f)
    
    
class AirQualityInput(BaseModel):
    Tm:float
    T:float
    SLP:float
    VV:float
    TM:float

@app.get("/")
async def home(request:Request):
    return templates.TemplateResponse("index.html",{"request":request,"prediction":None})

@app.post("/predict")
async def predict(request:Request,Tm:float=Form(...),T:float=Form(...),SLP:float=Form(...),VV:float=Form(...),TM:float=Form(...)):
    
    input_data=pd.DataFrame([[Tm,T,SLP,VV,TM]],columns=["Tm","T","SLP","VV","TM"])
    prediction=model.predict(input_data)[0]
    return templates.TemplateResponse("index.html",{"request":request,"prediction":round(prediction,2)})


@app.post("/api/predict")
async def api_predict(input_data: AirQualityInput):
    data = pd.DataFrame([input_data.dict()], columns=['Tm', 'T', 'SLP', 'VV', 'TM'])
    prediction = model.predict(data)[0]
    return {"prediction": round(prediction, 2)}