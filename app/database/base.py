from pymongo import MongoClient
from app.core.config import settings

class BaseRepository:
    client = MongoClient(settings.mongo_uri)
    collection_name = None
    
    
    def __init__(self):
        self.collection = self.client[settings.mongo_db_name][self.collection_name]
        
    
    @classmethod
    def shutdown(cls):
        cls.client.close()
        
        
    
    
