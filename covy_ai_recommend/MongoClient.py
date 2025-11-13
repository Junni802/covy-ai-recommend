# from pymongo import MongoClient
#
# def test_mongo_connection(uri="mongodb://127.0.0.1:27017"):
#     """MongoDB 연결 테스트"""
#     client = MongoClient(uri, serverSelectionTimeoutMS=5000)
#     try:
#         info = client.server_info()
#         print("MongoDB 연결 성공:", info)
#         return True
#     except Exception as e:
#         print("MongoDB 연결 실패:", e)
#         return False
#
# if __name__ == "__main__":
#     if test_mongo_connection():
#         print("MongoDB 연결 확인 완료! 학습 시작 가능.")
#     else:
#         print("MongoDB 연결 실패! 서버 상태 확인 필요.")