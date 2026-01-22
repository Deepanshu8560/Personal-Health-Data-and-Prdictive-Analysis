from datetime import datetime
import random
from app.schemas import health as schemas

class DataIngestionService:
    def normalize_fitbit_data(self, raw_data: dict) -> schemas.HealthMetricsCreate:
        """
        Normalize raw Fitbit data into HealthMetricsCreate schema.
        Assuming raw_data has specific Fitbit keys (mocked).
        """
        # Mock mapping logic
        steps = raw_data.get("summary", {}).get("steps", 0)
        calories = raw_data.get("summary", {}).get("caloriesOut", 0)
        
        # Sleep might be in a different structure
        sleep_minutes = raw_data.get("sleep", {}).get("totalMinutesAsleep", 0)
        sleep_hours = sleep_minutes / 60.0
        
        # Resting heart rate
        heart_rate = raw_data.get("heart_rate", {}).get("restingHeartRate", 70)
        
        return schemas.HealthMetricsCreate(
            steps=steps,
            calories_burned=float(calories),
            sleep_hours=sleep_hours,
            heart_rate_avg=float(heart_rate)
        )

    def mock_sync_provider(self, provider: str) -> dict:
        """
        Simulate fetching data from an external provider API.
        """
        # Return random mock data for demonstration
        return {
            "summary": {
                "steps": random.randint(3000, 15000),
                "caloriesOut": random.randint(1500, 3000)
            },
            "sleep": {
                "totalMinutesAsleep": random.randint(300, 540) # 5-9 hours
            },
            "heart_rate": {
                "restingHeartRate": random.randint(55, 85)
            }
        }

ingestion_service = DataIngestionService()
