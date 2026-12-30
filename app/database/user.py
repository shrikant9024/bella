
from pymongo.errors import DuplicateKeyError
from app.database.base import BaseRepository
from app.models.user import User

class UserRepository(BaseRepository):
    collection_name = "users"
    
    
    def ensure_indexes(self)->None:
        self.collection.create_index("email", unique=True)
        
    def create_user(self, user:User)->bool:
        doc = user.model_dump()
        doc["_id"] = doc.pop("emp_id")
        try:
            self.collection.insert_one(doc)
            return True
        except DuplicateKeyError:
            return False
        
        
    
    def get_user(self, email:str)->User:
        doc = self.collection.find_one({"email":email})
        if doc is None:
            return None
        
        doc["emp_id"] = doc.pop("_id")
        return User.model_validate(doc)
    
    
        
        
    