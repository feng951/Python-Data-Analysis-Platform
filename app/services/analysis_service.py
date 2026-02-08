import pandas as pd
import numpy as np
import json

def analyze_data(df, analysis_type):
    """执行数据分析操作"""
    if analysis_type == "basic":
        return basic_analysis(df)
    elif analysis_type == "correlation":
        return correlation_analysis(df)
    elif analysis_type == "distribution":
        return distribution_analysis(df)
    else:
        raise ValueError(f"不支持的分析类型: {analysis_type}")

def basic_analysis(df):
    """基本统计分析"""
    # 基本统计信息
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    stats = {}
    if numeric_cols:
        stats['numeric'] = df[numeric_cols].describe().to_dict()
    
    if categorical_cols:
        stats['categorical'] = {}
        for col in categorical_cols:
            stats['categorical'][col] = df[col].value_counts().head(10).to_dict()
    
    return {
        "analysis_type": "basic",
        "columns": {
            "numeric": numeric_cols,
            "categorical": categorical_cols
        },
        "stats": stats,
        "total_rows": len(df),
        "total_columns": len(df.columns)
    }

def correlation_analysis(df):
    """相关性分析"""
    # 只选择数值列
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(numeric_cols) < 2:
        return {
            "analysis_type": "correlation",
            "message": "需要至少两个数值列进行相关性分析",
            "numeric_columns": numeric_cols
        }
    
    # 计算相关性矩阵
    corr_matrix = df[numeric_cols].corr()
    
    return {
        "analysis_type": "correlation",
        "numeric_columns": numeric_cols,
        "correlation_matrix": corr_matrix.to_dict()
    }

def distribution_analysis(df):
    """分布分析"""
    # 只选择数值列
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    distribution = {}
    for col in numeric_cols:
        distribution[col] = {
            "min": float(df[col].min()),
            "max": float(df[col].max()),
            "mean": float(df[col].mean()),
            "median": float(df[col].median()),
            "std": float(df[col].std()),
            "q1": float(df[col].quantile(0.25)),
            "q3": float(df[col].quantile(0.75))
        }
    
    return {
        "analysis_type": "distribution",
        "numeric_columns": numeric_cols,
        "distribution": distribution
    }
