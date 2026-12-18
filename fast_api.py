import joblib
from typing import Annotated, Literal
import pandas as pd
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("Mental_Health_Model.pkl")

top_country = [
    "Other",
    "India",
    "USA",
    "Canada",
    "Australia",
    "UK",
    "Germany",
    "Mexico",
    "Turkey",
    "France",
]


class StudentInput(BaseModel):
    Age: Annotated[int, Field(..., ge=10, le=100, description="Age of the student")]
    Gender: Annotated[
        Literal["Male", "Female", "Other"],
        Field(..., description="Gender of the student"),
    ]
    Country: Annotated[
        str, Field(..., min_length=2, description="Country where the student lives")
    ]
    Academic_Level: Annotated[
        Literal["High School", "Undergraduate", "Graduate"],
        Field(..., description="Current academic level of the student"),
    ]
    Most_Used_Platform: Annotated[
        Literal[
            "Instagram",
            "TikTok",
            "YouTube",
            "WhatsApp",
            "Facebook",
            "Twitter",
            "Snapchat",
            "LinkedIn",
            "LINE",
            "KakaoTalk",
            "VKontakte",
            "WeChat",
            "Other",
        ],
        Field(..., description="Most used social media platform"),
    ]
    Purpose_Of_Use: Annotated[
        Literal[
            "Networking",
            "Education",
            "Entertainment",
            "News",
            "Socializing",
            "Work",
            "Other",
        ],
        Field(..., description="Primary purpose of using the platform"),
    ]
    Avg_Daily_Usage_Hours: Annotated[
        float,
        Field(..., ge=0.0, le=24.0, description="Average daily screen/social media usage in hours"),
    ]
    Daily_Unlocks: Annotated[
        int, Field(..., ge=0, description="Number of times the phone is unlocked per day")
    ]
    Study_Hours: Annotated[
        float, Field(..., ge=0.0, le=24.0, description="Daily study hours")
    ]
    Physical_Activity_Hours: Annotated[
        float, Field(..., ge=0.0, le=24.0, description="Daily physical activity in hours")
    ]
    Sleep_Hours_Per_Night: Annotated[
        float, Field(..., ge=0.0, le=24.0, description="Average sleep hours per night")
    ]
    Stress_Level: Annotated[
    Literal["Low", "Medium", "High",'Very High'],
    Field(..., description="Self-reported stress level"),
    ]


    @computed_field
    @property
    def Grouped_country(self) -> str:
        if self.Country in top_country:
            return self.Country
        return "Other"

class predictionResponse(BaseModel):
    predicted_mental_health: float
    

@app.post("/predict" , response_model=predictionResponse,status_code=status.HTTP_200_OK)
def predictfunc(data: StudentInput):
    try:
        input_df = pd.DataFrame(
            [
                {
                    "Age": data.Age,
                    "Gender": data.Gender,
                    
                    "Academic_Level": data.Academic_Level,
                    "Most_Used_Platform": data.Most_Used_Platform,
                    "Purpose_Of_Use": data.Purpose_Of_Use,
                    "Avg_Daily_Usage_Hours": data.Avg_Daily_Usage_Hours,
                    "Daily_Unlocks": data.Daily_Unlocks,
                    "Study_Hours": data.Study_Hours,
                    "Physical_Activity_Hours": data.Physical_Activity_Hours,
                    "Sleep_Hours_Per_Night": data.Sleep_Hours_Per_Night,
                    "Stress_Level": data.Stress_Level,
                    "Grouped_country": data.Grouped_country,
                }
            ]
        )

        prediction = model.predict(input_df)[0]
        return predictionResponse(predicted_mental_health=round(float(prediction),2))
    
        
        



    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Inference failure occurred: {str(e)}"
        )
