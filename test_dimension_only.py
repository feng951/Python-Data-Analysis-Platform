import pandas as pd

# 读取数据
df = pd.read_csv("sales_data.csv")

print("数据列：")
print(df.columns.tolist())

print("\n数值列：")
numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
print(numeric_cols)

print("\n分类列：")
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
print(categorical_cols)

# 测试维度分析
for cat_col in categorical_cols:
    if len(df[cat_col].unique()) <= 20:
        print(f"\n分析维度: {cat_col}")
        print(f"唯一值数量: {len(df[cat_col].unique())}")
        print(f"值分布: {df[cat_col].value_counts().to_dict()}")
        
        # 测试分组统计
        for num_col in numeric_cols:
            print(f"\n  分析指标: {num_col}")
            try:
                grouped_stats = df.groupby(cat_col)[num_col].agg({
                    'count': 'count',
                    'sum': 'sum',
                    'mean': 'mean',
                    'median': 'median',
                    'min': 'min',
                    'max': 'max',
                    'std': 'std'
                })
                print(f"  分组统计成功:")
                print(grouped_stats)
            except Exception as e:
                print(f"  分组统计失败: {e}")
