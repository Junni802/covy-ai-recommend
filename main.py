from covy_ai_recommend.train_model import train_model
from covy_ai_recommend.recommend import recommend
from covy_ai_recommend.utils import load_data_from_mongo

MONGO_URI = "mongodb://127.0.0.1:27017"
DB_NAME = "mydb"
COLLECTION_NAME = "cart_events"

if __name__ == "__main__":
    # 1. 모델 학습
    train_model()

    # 2. MongoDB에서 user_id 목록 가져오기
    df = load_data_from_mongo(MONGO_URI, DB_NAME, COLLECTION_NAME)
    user_ids = df['user_id'].unique()  # 모든 고유 사용자

    # 3. 추천 테스트
    for user_id in user_ids:
        recs = recommend(user_id)
        print(f"추천 상품 for user {user_id}: {recs}")
