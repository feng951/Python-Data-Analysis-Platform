import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.visualization_service import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_scatter_plot,
    create_box_plot,
    create_heatmap,
    create_histogram,
    create_multi_line_chart,
    create_stacked_bar_chart,
    generate_chart,
    get_chart_suggestions
)

def test_visualization():
    print("=" * 60)
    print("开始测试可视化功能")
    print("=" * 60)
    
    df = pd.read_csv('sales_data.csv')
    
    print(f"\n数据集信息:")
    print(f"- 行数: {len(df)}")
    print(f"- 列数: {len(df.columns)}")
    print(f"- 列名: {df.columns.tolist()}")
    
    print("\n" + "=" * 60)
    print("1. 测试获取图表建议")
    print("=" * 60)
    suggestions = get_chart_suggestions(df)
    print(f"建议数量: {len(suggestions['suggestions'])}")
    print(f"数值列: {suggestions['numeric_columns']}")
    print(f"分类列: {suggestions['categorical_columns']}")
    print("\n图表建议:")
    for i, suggestion in enumerate(suggestions['suggestions'], 1):
        print(f"{i}. {suggestion['chart_type']}: {suggestion['description']}")
        print(f"   参数示例: {suggestion['example_params']}")
    
    print("\n" + "=" * 60)
    print("2. 测试柱状图")
    print("=" * 60)
    result = generate_chart(
        df,
        'bar',
        x_column='产品名称',
        y_column='销售额(元)',
        title='产品销售额对比'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
        print(f"图表数据长度: {len(result['image'])} 字符")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("3. 测试折线图")
    print("=" * 60)
    result = generate_chart(
        df,
        'line',
        x_column='销售日期',
        y_column='销售额(元)',
        title='销售额趋势'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("4. 测试饼图")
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
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("5. 测试散点图")
    print("=" * 60)
    result = generate_chart(
        df,
        'scatter',
        x_column='销售量',
        y_column='销售额(元)',
        title='销量与销售额关系'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("6. 测试箱线图")
    print("=" * 60)
    result = generate_chart(
        df,
        'box',
        value_column='销售额(元)',
        group_column='地区',
        title='各区域销售额分布'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("7. 测试热力图")
    print("=" * 60)
    result = generate_chart(
        df,
        'heatmap',
        title='数值指标相关性分析'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("8. 测试直方图")
    print("=" * 60)
    result = generate_chart(
        df,
        'histogram',
        column='销售额(元)',
        title='销售额分布'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("9. 测试多折线图")
    print("=" * 60)
    result = generate_chart(
        df,
        'multi_line',
        x_column='销售日期',
        y_columns=['销售量', '销售额(元)'],
        title='销量与销售额趋势对比'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("10. 测试堆叠柱状图")
    print("=" * 60)
    result = generate_chart(
        df,
        'stacked_bar',
        x_column='产品名称',
        y_columns=['销售量', '销售额(元)'],
        title='产品销量与销售额堆叠分析'
    )
    print(f"结果: {result['success']}")
    if result['success']:
        print(f"消息: {result['message']}")
    else:
        print(f"错误: {result['error']}")
    
    print("\n" + "=" * 60)
    print("11. 测试不支持的图表类型")
    print("=" * 60)
    result = generate_chart(
        df,
        'unsupported_type',
        x_column='产品名称',
        y_column='销售额(元)'
    )
    print(f"结果: {result['success']}")
    print(f"错误信息: {result['error']}")
    
    print("\n" + "=" * 60)
    print("测试完成!")
    print("=" * 60)
    print("\n支持的图表类型:")
    print("- bar: 柱状图")
    print("- line: 折线图")
    print("- pie: 饼图")
    print("- scatter: 散点图")
    print("- box: 箱线图")
    print("- heatmap: 热力图")
    print("- histogram: 直方图")
    print("- multi_line: 多折线图")
    print("- stacked_bar: 堆叠柱状图")

if __name__ == "__main__":
    test_visualization()
