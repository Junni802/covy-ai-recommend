import pandas as pd
from sklearn.neighbors import NearestNeighbors
import joblib
from .utils import load_data_from_mongo

MODEL_PATH = "covy_ai_recommend/model.pkl"

def train_model():
    # MongoDB 연결 정보
    MONGO_URI = "mongodb://127.0.0.1:27017"
    DB_NAME = "mydb"
    COLLECTION_NAME = "cart_events"

    # 데이터 로드
    df = load_data_from_mongo(MONGO_URI, DB_NAME, COLLECTION_NAME)

    print("MongoDB에서 불러온 데이터 샘플:")
    print(df.head())       # 상위 5개 행 출력
    print(df.info())       # 데이터 타입과 null 여부 확인
    print(f"총 데이터 개수: {len(df)}")

    if df.empty:
        print("MongoDB에서 가져온 데이터가 비어있습니다.")
        return

    # ADD_TO_CART 이벤트만 필터링
    df = df[df['action_type'] == 'ADD_TO_CATRT']

    # 필요한 컬럼만 선택
    df = df[['user_id', 'goods_cd']]

    # user-product 매트릭스 만들기
    user_product = pd.pivot_table(df, index='user_id', columns='goods_cd', aggfunc='size', fill_value=0)

    # NearestNeighbors 모델 학습
    model = NearestNeighbors(metric='cosine', algorithm='brute')
    model.fit(user_product.values)

    # 모델 저장
    joblib.dump((model, user_product), MODEL_PATH)
    print("모델 학습 완료, 저장됨:", MODEL_PATH)

if __name__ == "__main__":
    train_model()
