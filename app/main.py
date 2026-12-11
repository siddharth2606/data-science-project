from fastapi import FastAPI

app = FastAPI(
  title = "seles prediction API",
  description="API for predicting sales using Machine Learning",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Sales Prediction API is running!"
    }
