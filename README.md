# 🏥 Personal Health Data Dashboard with Predictive Analytics

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Dash](https://img.shields.io/badge/Plotly_Dash-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Privacy First](https://img.shields.io/badge/Privacy-First-green?style=for-the-badge)

> A production-ready, privacy-focused health analytics platform that aggregates wearable data, applies local machine learning for predictive insights, and visualizes trends through a stunning interactive dashboard.

![Dashboard Preview](docs/images/dashboard_verification.png)

## 🚀 Features

*   **📊 Interactive Dashboard**: Built with Plotly Dash, featuring responsive "Stat Cards", trend lines, and heatmaps.
*   **🤖 Predictive Analytics**: Local ML models (Scikit-learn) predict **Sleep Quality**, **Fatigue Risk**, and **Activity Trends**.
*   **🔒 Privacy-First Architecture**: All data processing happens locally on your machine. Data is stored in SQLite and never leaves your control unless explicitly shared via the anonymization layer.
*   **⌚ Wearable Integration**: Architecture designed to ingest normalized data from providers like Fitbit and Google Fit (Simulated Mock Data ingestion included).
*   **⚡ High Performance**: Powered by **FastAPI** for asynchronous data processing and sub-200ms API response times.

## 🛠️ Tech Stack

*   **Backend**: FastAPI, Uvicorn, SQLAlchemy, Pydantic
*   **Frontend**: Plotly Dash, Dash Bootstrap Components, Custom CSS
*   **Database**: SQLite (Local), SQLAlchemy ORM
*   **Machine Learning**: Scikit-learn, NumPy, Pandas, PyTorch (ready)
*   **Tools**: Git, Docker (ready)

## 📂 Project Structure

```bash
📦 Personal-Health-Dashboard
├── 📂 app
│   ├── 📂 api          # FastAPI Routes & Endpoints
│   ├── 📂 core         # Config & Database Setup
│   ├── 📂 dashboard    # Dash UI, Layouts, Callbacks & Assets
│   ├── 📂 ml           # Predictive Models (Sleep, Fatigue)
│   ├── 📂 schemas      # Pydantic Data Models
│   └── 📂 services     # Business Logic (Ingestion, Privacy)
├── 📂 data             # Local SQLite Database
├── 📜 main.py          # Application Entry Point
└── 📜 requirements.txt # Project Dependencies
```

## ⚡ Getting Started

### Prerequisites

*   Python 3.10 or higher
*   pip

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/health-dashboard.git
    cd health-dashboard
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application**:
    ```bash
    python -m uvicorn main:app --reload
    ```

4.  **Access the Dashboard**:
    Open your browser and navigate to:
    [http://localhost:8000/dashboard/](http://localhost:8000/dashboard/)

## 🧪 Testing the API

The project comes with auto-generated Swagger documentation.
1.  Navigate to `http://localhost:8000/docs`.
2.  Use the `/ingestion/sync/{user_id}` endpoint to generate mock wearable data.
3.  Check the Dashboard to see the new data populated in real-time.

## 🔮 Future Roadmap

*   [ ] Integration with real Fitbit API (OAuth2).
*   [ ] Docker Compose setup for one-click deployment.
*   [ ] Migration to PostgreSQL for high-scale users.
*   [ ] Mobile-responsive layout optimizations.

## 📄 License

This project is open-source and available under the MIT License.
