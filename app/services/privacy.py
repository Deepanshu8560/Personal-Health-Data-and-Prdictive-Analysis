import random
from app.schemas import health as schemas

class PrivacyService:
    def anonymize_metrics(self, metrics: schemas.HealthMetrics) -> dict:
        """
        Strip personal identifiers from metrics.
        """
        data = metrics.dict()
        data.pop("user_id", None)
        data.pop("id", None)
        # Add noise or generalization if needed
        return data

    def get_community_trends(self) -> dict:
        """
        Mock aggregated community data.
        """
        return {
            "avg_steps": random.randint(6000, 8000),
            "avg_sleep": random.uniform(6.5, 7.5),
            "avg_activity_score": random.uniform(5.0, 7.0)
        }

privacy_service = PrivacyService()
