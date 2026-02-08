import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.visualization_service import create_pie_chart, generate_chart

def test_pie_chart():
    print("=" * 60)
    print("测试饼图功能")
    print("=" * 60)
    
    df = pd.read_csv('data/shiju.csv')
    
    print(f"\n数据集信息:")
    print(f"- 行数: {len(df)}")
    print(f"- 列数: {len(df.columns)}")
    print(f"- 列名: {df.columns.tolist()}")
    
    print("\n" + "=" * 60)
    print("1. 测试按地区生成饼图")
    print("=" * 60)
    result = generate_chart(
        df,
        'pie',
        label_column='地区',
        value_column='销售额(元)',
        title='各区域销售额占比'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
        print(f"图表数据长度: {len(result['image'])} 字符")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("2. 测试按产品名称生成饼图")
    print("=" * 60)
    result = generate_chart(
        df,
        'pie',
        label_column='产品名称',
        value_column='销售量',
        title='各产品销量占比'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60)

if __name__ == "__main__":
    test_pie_chart()
