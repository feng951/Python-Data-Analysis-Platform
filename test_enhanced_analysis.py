import requests
import json

BASE_URL = "http://localhost:8000"

def test_dimension_analysis():
    """测试维度分析"""
    print("=== 维度分析 ===")
    url = f"{BASE_URL}/analyze/shiju.csv"
    response = requests.post(url, params={"analysis_type": "dimension"})
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_trend_analysis():
    """测试趋势分析"""
    print("\n=== 趋势分析 ===")
    url = f"{BASE_URL}/analyze/shiju.csv"
    response = requests.post(url, params={"analysis_type": "trend"})
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_comparison_analysis():
    """测试对比分析"""
    print("\n=== 对比分析 ===")
    url = f"{BASE_URL}/analyze/shiju.csv"
    response = requests.post(url, params={"analysis_type": "comparison"})
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_comprehensive_analysis():
    """测试综合分析"""
    print("\n=== 综合分析 ===")
    url = f"{BASE_URL}/analyze/shiju.csv"
    response = requests.post(url, params={"analysis_type": "comprehensive"})
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"分析类型: {result.get('analysis_type')}")
    print(f"数据摘要: {json.dumps(result.get('summary', {}), indent=2, ensure_ascii=False)}")
    print(f"关键指标: {json.dumps(result.get('key_metrics', {}), indent=2, ensure_ascii=False)}")
    
    # 维度分析结果
    dimension_results = result.get('dimension_analysis', {})
    if dimension_results:
        print(f"\n维度分析结果:")
        for dim_name, dim_data in dimension_results.items():
            print(f"\n维度: {dim_name}")
            print(f"  唯一值数量: {dim_data.get('unique_count')}")
            print(f"  值分布: {dim_data.get('value_counts')}")
            print(f"  指标统计:")
            for metric_name, metric_values in dim_data.get('metrics', {}).items():
                print(f"    {metric_name}:")
                for stat_name, stat_value in metric_values.items():
                    print(f"      {stat_name}: {stat_value}")

if __name__ == "__main__":
    try:
        test_dimension_analysis()
        test_trend_analysis()
        test_comparison_analysis()
        test_comprehensive_analysis()
        print("\n=== 所有增强分析测试完成 ===")
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
