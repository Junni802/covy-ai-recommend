import joblib
import pandas as pd

MODEL_PATH = "covy_ai_recommend/model.pkl"

def recommend(user_id: str, top_n: int = 5):
    model, user_product = joblib.load(MODEL_PATH)

    if user_id not in user_product.index:
        print(f"사용자 {user_id} 데이터 없음")
        return []

    user_vector = user_product.loc[user_id].values.reshape(1, -1)

    n_neighbors = min(top_n + 1, len(user_product))  # 샘플 수보다 크지 않게 제한
    distances, indices = model.kneighbors(user_vector, n_neighbors=n_neighbors)

    recommended_products = []
    for idx in indices[0]:
        recommended_products.extend(user_product.columns[user_product.iloc[idx] > 0])

    # 본인 장바구니 제외
    user_products = set(user_product.loc[user_id][user_product.loc[user_id] > 0].index)
    recommended_products = [p for p in recommended_products if p not in user_products]

    return recommended_products[:top_n]

