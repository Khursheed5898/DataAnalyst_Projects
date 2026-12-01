import os
import json
import uuid
from datetime import datetime, timezone
from typing import List, Dict, Any, Optional

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB_NAME", "avid_analytics")
FALLBACK_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "mongodb_events.json")

class MockCollection:
    """In-memory + JSON backed fallback when local MongoDB server is not running."""
    def __init__(self, file_path: str):
        self.file_path = file_path
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        self.data: List[Dict[str, Any]] = self._load()

    def _load(self) -> List[Dict[str, Any]]:
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, default=str, indent=2)

    def insert_one(self, doc: Dict[str, Any]):
        doc_copy = dict(doc)
        if "_id" not in doc_copy:
            doc_copy["_id"] = str(uuid.uuid4())
        self.data.append(doc_copy)
        self._save()
        class Result:
            inserted_id = doc_copy["_id"]
        return Result()

    def insert_many(self, docs: List[Dict[str, Any]]):
        for doc in docs:
            self.insert_one(doc)

    def find(self, query: Optional[Dict[str, Any]] = None, projection: Optional[Dict[str, Any]] = None):
        results = []
        for doc in self.data:
            match = True
            if query:
                for k, v in query.items():
                    if doc.get(k) != v:
                        match = False
                        break
            if match:
                results.append(dict(doc))
        class Cursor:
            def __init__(self, items):
                self.items = items
            def sort(self, key, direction=-1):
                self.items.sort(key=lambda x: x.get(key, ""), reverse=(direction == -1))
                return self
            def limit(self, n):
                self.items = self.items[:n]
                return self
            def __iter__(self):
                return iter(self.items)
            def __list__(self):
                return self.items
        return Cursor(results)

    def count_documents(self, query: Optional[Dict[str, Any]] = None) -> int:
        return len(list(self.find(query)))

    def delete_many(self, query: Optional[Dict[str, Any]] = None):
        if not query:
            self.data = []
        else:
            self.data = [d for d in self.data if not all(d.get(k) == v for k, v in query.items())]
        self._save()

def get_database():
    try:
        from pymongo import MongoClient
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=1500)
        # Test connection
        client.admin.command('ping')
        print(f"[MongoDB] Successfully connected to live MongoDB instance ({MONGO_URI}).")
        db = client[DB_NAME]
        return db, "mongodb"
    except Exception as e:
        print(f"[MongoDB] Live MongoDB server unavailable ({e}). Using persistent JSON document storage fallback.")
        class LocalDB:
            def __init__(self):
                self.recruiter_queries = MockCollection(FALLBACK_FILE)
            def __getitem__(self, item):
                if item == "recruiter_queries":
                    return self.recruiter_queries
                return MockCollection(os.path.join(os.path.dirname(FALLBACK_FILE), f"{item}.json"))
        return LocalDB(), "json_fallback"

db, storage_mode = get_database()
queries_collection = db["recruiter_queries"]
