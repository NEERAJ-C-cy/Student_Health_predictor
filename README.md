# 🎓 Student Health Predictor

A machine learning web API that predicts a student's health status from lifestyle and academic inputs. It is built with **FastAPI**, validates every request with **Pydantic**, and is ready to deploy.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-e92063)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Running the API](#-running-the-api)
- [API Documentation](#-api-documentation)
- [Input Validation](#-input-validation)
- [Model Details](#-model-details)
- [Deployment](#-deployment)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🔍 Overview

Student health is closely linked to academic performance and well-being. **Student Health Predictor** takes a student's details (for example sleep, activity, study hours and stress level), passes them through a trained machine learning model, and returns a health prediction through a fast, well-validated REST API.

The project covers the full workflow: data preparation, model training, API development, input validation and deployment.

---

## ✨ Features

- ⚡ **Fast REST API** built with FastAPI
- ✅ **Strict input validation** using Pydantic models (types, ranges, required fields)
- 🤖 **Pre-trained ML model** loaded once at startup for quick predictions
- 📄 **Auto-generated interactive docs** (Swagger UI and ReDoc)
- ❤️ **Health-check endpoint** for monitoring
- 🚀 **Deployment ready** (Uvicorn, optional Docker)

---

## 🛠 Tech Stack

| Layer            | Technology                     |
| ---------------- | ------------------------------ |
| Language         | Python 3.10+                   |
| API Framework    | FastAPI                        |
| Validation       | Pydantic                       |
| ML               | scikit-learn, pandas, NumPy    |
| Model Storage    | joblib / pickle                |
| Server           | Uvicorn                        |
| Deployment       | Render / Railway / Docker      |

> Update the ML libraries above to match what you actually used.

---

## 📁 Project Structure

```
Student_Health_predictor/
├── app/
│   ├── main.py            # FastAPI app and routes
│   ├── schemas.py         # Pydantic request/response models
│   ├── model.py           # Model loading and prediction logic
│   └── __init__.py
├── model/
│   └── model.pkl          # Trained ML model
├── notebooks/
│   └── training.ipynb     # Data analysis and model training
├── data/
│   └── student_data.csv   # Dataset (if shareable)
├── requirements.txt
├── Dockerfile             # Optional
├── .gitignore
└── README.md
```

> Adjust file names to match your repository.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/NEERAJ-C-cy/Student_Health_predictor.git
cd Student_Health_predictor

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Running the API

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

---

## 📖 API Documentation

Once the server is running, open:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### Endpoints

| Method | Endpoint   | Description                          |
| ------ | ---------- | ------------------------------------ |
| GET    | `/`        | Welcome message                      |
| GET    | `/health`  | API health check                     |
| POST   | `/predict` | Get a student health prediction      |

### Example Request

`POST /predict`

```json
{
  "age": 20,
  "sleep_hours": 6.5,
  "study_hours": 4,
  "physical_activity_hours": 1.5,
  "stress_level": 7
}
```

### Example Response

```json
{
  "prediction": "At Risk",
  "confidence": 0.87
}
```

> Replace the fields above with the actual input features your model uses.

### cURL Example

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"age": 20, "sleep_hours": 6.5, "study_hours": 4, "physical_activity_hours": 1.5, "stress_level": 7}'
```

---

## ✅ Input Validation

All incoming data is validated with **Pydantic** before it reaches the model. This prevents bad data from causing wrong predictions or server errors.

```python
from pydantic import BaseModel, Field

class StudentInput(BaseModel):
    age: int = Field(..., ge=10, le=40, description="Student age in years")
    sleep_hours: float = Field(..., ge=0, le=24)
    study_hours: float = Field(..., ge=0, le=24)
    physical_activity_hours: float = Field(..., ge=0, le=24)
    stress_level: int = Field(..., ge=1, le=10)
```

If a value is missing, has the wrong type, or is out of range, the API returns a clear `422 Unprocessable Entity` error that explains what is wrong.

---

## 🤖 Model Details

- **Problem type:** Classification
- **Algorithm:** *(e.g., Random Forest / Logistic Regression)*
- **Dataset:** *(source and size)*
- **Features used:** age, sleep hours, study hours, physical activity, stress level
- **Target:** Student health status
- **Evaluation metrics:** *(e.g., Accuracy: 0.90, F1-score: 0.88)*

The full training process is in `notebooks/training.ipynb`.

---

## ☁️ Deployment

### Option 1: Render / Railway

1. Push the project to GitHub.
2. Create a new **Web Service** and connect your repository.
3. Set the build command:
   ```bash
   pip install -r requirements.txt
   ```
4. Set the start command:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

### Option 2: Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t student-health-predictor .
docker run -p 8000:8000 student-health-predictor
```

**Live demo:** *(add your deployed URL here)*

---

## 🔮 Future Improvements

- Add a simple frontend (Streamlit or React)
- Add authentication and rate limiting
- Store prediction history in a database
- Add unit tests with `pytest`
- Set up CI/CD with GitHub Actions
- Retrain the model with more data and compare algorithms

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Your Name**
- GitHub: [@NEERAJ-C-cy](https://github.com/NEERAJ-C-cy)
- LinkedIn: [your-profile](https://linkedin.com/in/your-profile)

⭐ If you found this project useful, consider giving it a star!
