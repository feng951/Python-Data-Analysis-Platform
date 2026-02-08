import pandas as pd
import numpy as np
from datetime import datetime

def analyze_data(df, analysis_type):
    """执行数据分析操作"""
    if analysis_type == "basic":
        return basic_analysis(df)
    elif analysis_type == "correlation":
        return correlation_analysis(df)
    elif analysis_type == "distribution":
        return distribution_analysis(df)
    elif analysis_type == "dimension":
        return dimension_analysis(df)
    elif analysis_type == "trend":
        return trend_analysis(df)
    elif analysis_type == "comparison":
        return comparison_analysis(df)
    elif analysis_type == "comprehensive":
        return comprehensive_analysis(df)
    else:
        raise ValueError(f"不支持的分析类型: {analysis_type}")

def basic_analysis(df):
    """基本统计分析"""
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

def dimension_analysis(df):
    """维度指标分析 - 按分类维度进行聚合统计"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    dimension_results = {}
    
    # 对每个分类列进行维度分析
    for cat_col in categorical_cols:
        if len(df[cat_col].unique()) <= 20:  # 只分析类别数不超过20的列
            dimension_stats = {}
            
            # 按该维度分组，计算数值指标的统计
            for num_col in numeric_cols:
                # 分别计算各项统计指标
                grouped = df.groupby(cat_col)[num_col]
                
                dimension_stats[num_col] = {}
                for group_name in df[cat_col].unique():
                    group_data = grouped.get_group(group_name)
                    if len(group_data) > 0:
                        dimension_stats[num_col][group_name] = {
                            'count': int(len(group_data)),
                            'sum': float(group_data.sum()),
                            'mean': float(group_data.mean()),
                            'median': float(group_data.median()),
                            'min': float(group_data.min()),
                            'max': float(group_data.max()),
                            'std': float(group_data.std()) if len(group_data) > 1 else 0
                        }
            
            dimension_results[cat_col] = {
                "unique_count": int(df[cat_col].nunique()),
                "value_counts": df[cat_col].value_counts().to_dict(),
                "metrics": dimension_stats
            }
    
    return {
        "analysis_type": "dimension",
        "dimension_results": dimension_results,
        "total_dimensions": len(dimension_results)
    }

def safe_float(value):
    """安全转换为浮点数，处理NaN和Inf"""
    if pd.isna(value):
        return None
    elif np.isinf(value):
        return None
    elif isinstance(value, (np.integer, np.floating)):
        return float(value)
    else:
        return value

def trend_analysis(df):
    """趋势分析 - 识别数值列的趋势特征"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    trend_results = {}
    
    for col in numeric_cols:
        values = df[col].dropna()
        if len(values) > 1:
            # 计算趋势指标
            first_val = safe_float(values.iloc[0])
            last_val = safe_float(values.iloc[-1])
            
            if first_val and first_val != 0:
                growth_rate = safe_float((last_val - first_val) / first_val * 100)
            else:
                growth_rate = 0
            
            # 计算移动平均
            window = min(5, len(values))
            moving_avg = safe_float(values.rolling(window=window).mean().iloc[-1]) if len(values) >= window else safe_float(values.mean())
            
            # 计算变化率
            if len(values) > 1:
                changes = values.pct_change().dropna()
                avg_change_rate = safe_float(changes.mean() * 100)
                volatility = safe_float(changes.std() * 100)
            else:
                avg_change_rate = 0
                volatility = 0
            
            trend_results[col] = {
                "first_value": first_val,
                "last_value": last_val,
                "total_change": safe_float(last_val - first_val) if first_val and last_val else None,
                "growth_rate": growth_rate,
                "moving_avg": moving_avg,
                "avg_change_rate": avg_change_rate,
                "volatility": volatility,
                "trend_direction": "上升" if growth_rate and growth_rate > 0 else "下降" if growth_rate and growth_rate < 0 else "平稳"
            }
    
    return {
        "analysis_type": "trend",
        "trend_results": trend_results,
        "total_metrics": len(trend_results)
    }

def comparison_analysis(df):
    """对比分析 - 不同维度间的对比"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    comparison_results = {}
    
    # 数值列之间的对比
    if len(numeric_cols) >= 2:
        comparison_results["numeric_comparison"] = {}
        for i, col1 in enumerate(numeric_cols):
            for col2 in numeric_cols[i+1:]:
                correlation = safe_float(df[col1].corr(df[col2]))
                comparison_results["numeric_comparison"][f"{col1}_vs_{col2}"] = {
                    "correlation": correlation,
                    "relationship": "正相关" if correlation and correlation > 0.3 else "负相关" if correlation and correlation < -0.3 else "弱相关"
                }
    
    # 分类维度的对比
    if len(categorical_cols) >= 2:
        comparison_results["categorical_comparison"] = {}
        for i, col1 in enumerate(categorical_cols):
            for col2 in categorical_cols[i+1:]:
                # 交叉表分析
                crosstab = pd.crosstab(df[col1], df[col2])
                comparison_results["categorical_comparison"][f"{col1}_vs_{col2}"] = {
                    "crosstab": crosstab.to_dict(),
                    "total_combinations": int(len(crosstab))
                }
    
    return {
        "analysis_type": "comparison",
        "comparison_results": comparison_results
    }

def comprehensive_analysis(df):
    """综合分析 - 多维度全面分析"""
    # 基本统计
    basic = basic_analysis(df)
    
    # 维度分析
    dimension = dimension_analysis(df)
    
    # 趋势分析
    trend = trend_analysis(df)
    
    # 对比分析
    comparison = comparison_analysis(df)
    
    # 关键指标汇总
    key_metrics = {}
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    for col in numeric_cols:
        mean_val = safe_float(df[col].mean())
        key_metrics[col] = {
            "total": safe_float(df[col].sum()),
            "average": mean_val,
            "max": safe_float(df[col].max()),
            "min": safe_float(df[col].min()),
            "range": safe_float(df[col].max() - df[col].min()),
            "coefficient_of_variation": safe_float(df[col].std() / mean_val * 100) if mean_val and mean_val != 0 else 0
        }
    
    return {
        "analysis_type": "comprehensive",
        "summary": {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "numeric_columns": len(numeric_cols),
            "categorical_columns": len(df.select_dtypes(include=['object']).columns)
        },
        "key_metrics": key_metrics,
        "basic_stats": basic.get("stats", {}),
        "dimension_analysis": dimension.get("dimension_results", {}),
        "trend_analysis": trend.get("trend_results", {}),
        "comparison_analysis": comparison.get("comparison_results", {})
    }

def correlation_analysis(df):
    """相关性分析"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if len(numeric_cols) < 2:
        return {
            "analysis_type": "correlation",
            "message": "需要至少两个数值列进行相关性分析",
            "numeric_columns": numeric_cols
        }
    
    corr_matrix = df[numeric_cols].corr()
    
    # 清理NaN值
    clean_matrix = {}
    for col1 in corr_matrix.index:
        clean_matrix[col1] = {}
        for col2 in corr_matrix.columns:
            clean_matrix[col1][col2] = safe_float(corr_matrix.loc[col1, col2])
    
    return {
        "analysis_type": "correlation",
        "numeric_columns": numeric_cols,
        "correlation_matrix": clean_matrix
    }

def distribution_analysis(df):
    """分布分析"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    distribution = {}
    for col in numeric_cols:
        distribution[col] = {
            "min": safe_float(df[col].min()),
            "max": safe_float(df[col].max()),
            "mean": safe_float(df[col].mean()),
            "median": safe_float(df[col].median()),
            "std": safe_float(df[col].std()),
            "q1": safe_float(df[col].quantile(0.25)),
            "q3": safe_float(df[col].quantile(0.75)),
            "iqr": safe_float(df[col].quantile(0.75) - df[col].quantile(0.25)),
            "skewness": safe_float(df[col].skew()),
            "kurtosis": safe_float(df[col].kurtosis())
        }
    
    return {
        "analysis_type": "distribution",
        "numeric_columns": numeric_cols,
        "distribution": distribution
    }
