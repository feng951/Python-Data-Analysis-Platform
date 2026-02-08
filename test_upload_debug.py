import requests
import traceback

# 测试数据上传
url = "http://localhost:8000/upload"
files = {"file": open("shiju.csv", "rb")}

try:
    response = requests.post(url, files=files)
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    print(f"响应JSON: {response.json()}")
except Exception as e:
    print(f"错误: {e}")
    traceback.print_exc()
