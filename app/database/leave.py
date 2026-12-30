from app.models.leave import Leave, LeaveStatus
from app.database.base import BaseRepository
from datetime import date


class LeaveRepository(BaseRepository):
    collection_name = "leaves"

    def create_leaves(self, leave: Leave) -> None:
        doc = {
            "_id": leave.leave_id,
            "emp_id": leave.emp_id,
            "from_date": leave.from_date.isoformat(),
            "to_date": leave.to_date.isoformat(),
            "reason": leave.reason,
            "status": leave.status,
            "created_at": leave.created_at,
        }

        self.collection.insert_one(doc)

    def get_leaves(self, emp_id: str) -> list[Leave]:
        docs = self.collection.find({"emp_id": emp_id}).sort("created_at", -1)

        leaves = []
        for doc in docs:
            doc["leave_id"] = doc.pop("_id")
            leaves.append(Leave.model_validate(doc))
        return leaves

    def has_overlap(self, emp_id: str, from_date: date, to_date: date) -> bool:
        doc = self.collection.find_one(
            {
                "emp_id": emp_id,
                "status": {"$in": [LeaveStatus.PENDING, LeaveStatus.APPROVED]},
                "from_date": {"$lte": to_date.isoformat()},
                "to_date": {"$gte": from_date.isoformat()},
            }
        )
        return doc is not None

    def get_leave(self, leave_id: str):

        doc = self.collection.find_one({"_id": leave_id})
        if doc is None:
            return None

        doc["leave_id"] = doc.pop("_id")
        return Leave.model_validate(doc)

    def update_leave_status(self, leave_id: str, status: LeaveStatus) -> bool:
        result = self.collection.update_one(
            {"_id": leave_id, "status": LeaveStatus.PENDING},
            {"$set": {"status": status}},
        )
        
        return result.modified_count == 1
