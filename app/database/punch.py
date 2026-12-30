from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from pymongo.errors import DuplicateKeyError

from app.database.base import BaseRepository
from app.models.punch import PunchEvent


IST = ZoneInfo("Asia/Kolkata")


class PunchRepository(BaseRepository):
    collection_name = "punches"

    def create_punch(self, event: PunchEvent) -> bool:
        try:
            self.collection.insert_one(event.model_dump())
            return True
        except DuplicateKeyError:
            return False

    def get_punches(self, emp_id: str, limit: int = 50) -> list[PunchEvent]:
        pipeline = [
            {"$match": {"emp_id": emp_id}},
            {"$project": {"_id": 0}},
            {"$sort": {"punch_time": -1}},
            {"$limit": limit},
        ]
        cursor = self.collection.aggregate(pipeline)
        return [PunchEvent.model_validate(doc) for doc in cursor]

    def get_day_punch(self, emp_id: str, day: date) -> list[PunchEvent]:
        start = int(datetime.combine(day, time.min, IST).timestamp())
        end = int(datetime.combine(day + timedelta(days=1), time.min, IST).timestamp())

        docs = self.collection.find(
            {"emp_id": emp_id, "punch_time": {"$gte": start, "$lt": end}},
            {"_id": 0},
        ).sort("punch_time", 1)

        return [PunchEvent.model_validate(doc) for doc in docs]
