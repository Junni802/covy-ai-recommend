import pandas as pd
from pymongo import MongoClient

def load_data_from_mongo(uri: str, db_name: str, collection_name: str) -> pd.DataFrame:
    """MongoDB에서 데이터 불러오기"""
    client = MongoClient(uri)
    db = client[db_name]
    collection = db[collection_name]

    data = list(collection.find({}))  # 모든 문서 조회
    df = pd.DataFrame(data)
    client.close()
    return df
