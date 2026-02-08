import pandas as pd
import os

def read_file(file_path):
    """读取上传的文件并返回DataFrame"""
    file_extension = os.path.splitext(file_path)[1].lower()
    
    if file_extension == '.csv':
        return pd.read_csv(file_path)
    elif file_extension == '.xlsx':
        return pd.read_excel(file_path)
    elif file_extension == '.json':
        return pd.read_json(file_path)
    else:
        raise ValueError(f"不支持的文件格式: {file_extension}")

def clean_data(df):
    """执行数据清洗操作"""
    # 移除重复行
    df = df.drop_duplicates()
    
    # 移除完全为空的列
    df = df.dropna(axis=1, how='all')
    
    # 移除完全为空的行
    df = df.dropna(axis=0, how='all')
    
    # 填充缺失值（根据列类型）
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())
        elif pd.api.types.is_object_dtype(df[col]):
            df[col] = df[col].fillna('未知')
    
    # 重置索引
    df = df.reset_index(drop=True)
    
    return df
