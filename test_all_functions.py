import requests
import json

BASE_URL = "http://localhost:8000"

def test_upload():
    print("=== 测试文件上传 ===")
    url = f"{BASE_URL}/upload"
    files = {"file": open("shiju.csv", "rb")}
    response = requests.post(url, files=files)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    return response.json()

def test_data_list():
    print("\n=== 测试获取数据列表 ===")
    url = f"{BASE_URL}/data/list"
    response = requests.get(url)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_data_detail():
    print("\n=== 测试获取数据详情 ===")
    url = f"{BASE_URL}/data/shiju.csv"
    response = requests.get(url)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_clean():
    print("\n=== 测试数据清洗 ===")
    url = f"{BASE_URL}/clean/shiju.csv"
    response = requests.post(url)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_analyze():
    print("\n=== 测试数据分析 ===")
    url = f"{BASE_URL}/analyze/shiju.csv"
    response = requests.post(url, params={"analysis_type": "basic"})
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

if __name__ == "__main__":
    try:
        test_upload()
        test_data_list()
        test_data_detail()
        test_clean()
        test_analyze()
        print("\n=== 所有测试完成 ===")
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
