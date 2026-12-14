
from datetime import datetime, timezone

from pymongo.errors import PyMongoError

from app.database import database


class DatabaseService:
    def __init__(self):
        self.collection = database["inspection_reports"]

    def save_report(self, report: dict) -> dict:
        report["created_at"] = datetime.now(timezone.utc)

        try:
            result = self.collection.insert_one(report)

            return {
                "saved": True,
                "report_id": str(result.inserted_id),
            }

        except PyMongoError as error:
            return {
                "saved": False,
                "error": str(error),
            }

    def get_reports(self, limit: int = 50) -> list:
        try:
            reports = self.collection.find().sort(
                "created_at", -1
            ).limit(limit)

            results = []

            for report in reports:
                report["_id"] = str(report["_id"])
                results.append(report)

            return results

        except PyMongoError:
            return []


database_service = DatabaseService()
