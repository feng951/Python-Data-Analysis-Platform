import requests
import json

BASE_URL = "http://localhost:8000"

def upload_sales_data():
    """上传销售数据"""
    print("=== 上传销售数据 ===")
    url = f"{BASE_URL}/upload"
    files = {"file": open("sales_data.csv", "rb")}
    response = requests.post(url, files=files)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")

def test_dimension_analysis():
    """测试维度分析"""
    print("\n=== 维度分析 ===")
    url = f"{BASE_URL}/analyze/sales_data.csv"
    response = requests.post(url, params={"analysis_type": "dimension"})
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"分析类型: {result.get('analysis_type')}")
    print(f"总维度数: {result.get('total_dimensions')}")
    
    dimension_results = result.get('dimension_results', {})
    for dim_name, dim_data in dimension_results.items():
        print(f"\n维度: {dim_name}")
        print(f"  唯一值数量: {dim_data.get('unique_count')}")
        print(f"  值分布: {dim_data.get('value_counts')}")
        print(f"  指标统计:")
        for metric_name, metric_values in dim_data.get('metrics', {}).items():
            print(f"    {metric_name}:")
            for stat_name, stat_value in metric_values.items():
                print(f"      {stat_name}: {stat_value}")

def test_trend_analysis():
    """测试趋势分析"""
    print("\n=== 趋势分析 ===")
    url = f"{BASE_URL}/analyze/sales_data.csv"
    response = requests.post(url, params={"analysis_type": "trend"})
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"分析类型: {result.get('analysis_type')}")
    print(f"总指标数: {result.get('total_metrics')}")
    
    trend_results = result.get('trend_results', {})
    for metric_name, trend_data in trend_results.items():
        print(f"\n指标: {metric_name}")
        print(f"  首值: {trend_data.get('first_value')}")
        print(f"  末值: {trend_data.get('last_value')}")
        print(f"  总变化: {trend_data.get('total_change')}")
        print(f"  增长率: {trend_data.get('growth_rate')}%")
        print(f"  移动平均: {trend_data.get('moving_avg')}")
        print(f"  平均变化率: {trend_data.get('avg_change_rate')}%")
        print(f"  波动性: {trend_data.get('volatility')}%")
        print(f"  趋势方向: {trend_data.get('trend_direction')}")

def test_comparison_analysis():
    """测试对比分析"""
    print("\n=== 对比分析 ===")
    url = f"{BASE_URL}/analyze/sales_data.csv"
    response = requests.post(url, params={"analysis_type": "comparison"})
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"分析类型: {result.get('analysis_type')}")
    
    comparison_results = result.get('comparison_results', {})
    
    if "numeric_comparison" in comparison_results:
        print(f"\n数值指标对比:")
        for comp_name, comp_data in comparison_results["numeric_comparison"].items():
            print(f"  {comp_name}:")
            print(f"    相关系数: {comp_data.get('correlation')}")
            print(f"    关系类型: {comp_data.get('relationship')}")
    
    if "categorical_comparison" in comparison_results:
        print(f"\n分类维度对比:")
        for comp_name, comp_data in comparison_results["categorical_comparison"].items():
            print(f"  {comp_name}:")
            print(f"    交叉表: {comp_data.get('crosstab')}")
            print(f"    组合数: {comp_data.get('total_combinations')}")

def test_comprehensive_analysis():
    """测试综合分析"""
    print("\n=== 综合分析 ===")
    url = f"{BASE_URL}/analyze/sales_data.csv"
    response = requests.post(url, params={"analysis_type": "comprehensive"})
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"分析类型: {result.get('analysis_type')}")
    print(f"数据摘要: {json.dumps(result.get('summary', {}), indent=2, ensure_ascii=False)}")
    print(f"关键指标: {json.dumps(result.get('key_metrics', {}), indent=2, ensure_ascii=False)}")

if __name__ == "__main__":
    try:
        upload_sales_data()
        test_dimension_analysis()
        test_trend_analysis()
        test_comparison_analysis()
        test_comprehensive_analysis()
        print("\n=== 所有增强分析测试完成 ===")
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
