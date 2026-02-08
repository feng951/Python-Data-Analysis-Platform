import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import base64
from io import BytesIO
from typing import Optional, Dict, Any, List
import matplotlib
matplotlib.use('Agg')

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def create_bar_chart(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str = "柱状图",
    color: str = "#3498db",
    figsize: tuple = (10, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    try:
        df_clean[y_column] = pd.to_numeric(df_clean[y_column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[y_column])
    
    if df_clean[x_column].dtype == 'object':
        grouped = df_clean.groupby(x_column)[y_column].sum().sort_values(ascending=False)
        grouped.plot(kind='bar', ax=ax, color=color)
    else:
        ax.bar(df_clean[x_column], df_clean[y_column], color=color)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(x_column, fontsize=12)
    ax.set_ylabel(y_column, fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_line_chart(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str = "折线图",
    color: str = "#e74c3c",
    figsize: tuple = (12, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    try:
        df_clean[y_column] = pd.to_numeric(df_clean[y_column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[y_column])
    
    df_sorted = df_clean.sort_values(x_column)
    ax.plot(df_sorted[x_column], df_sorted[y_column], 
            marker='o', color=color, linewidth=2, markersize=6)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(x_column, fontsize=12)
    ax.set_ylabel(y_column, fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_pie_chart(
    df: pd.DataFrame,
    label_column: str,
    value_column: str,
    title: str = "饼图",
    figsize: tuple = (10, 8)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    
    try:
        df_clean[value_column] = pd.to_numeric(df_clean[value_column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[value_column])
    
    grouped = df_clean.groupby(label_column)[value_column].sum().sort_values(ascending=False)
    
    grouped = grouped[grouped > 0]
    
    colors = plt.cm.Set3(range(len(grouped)))
    wedges, texts, autotexts = ax.pie(
        grouped.values,
        labels=grouped.index,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        textprops={'fontsize': 10}
    )
    
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    plt.axis('equal')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_scatter_plot(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
    title: str = "散点图",
    color_column: Optional[str] = None,
    figsize: tuple = (10, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    try:
        df_clean[x_column] = pd.to_numeric(df_clean[x_column], errors='coerce')
        df_clean[y_column] = pd.to_numeric(df_clean[y_column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[x_column, y_column])
    
    if color_column and color_column in df_clean.columns:
        scatter = ax.scatter(df_clean[x_column], df_clean[y_column], 
                           c=df_clean[color_column], 
                           cmap='viridis', 
                           alpha=0.6, s=100)
        plt.colorbar(scatter, ax=ax, label=color_column)
    else:
        ax.scatter(df_clean[x_column], df_clean[y_column], alpha=0.6, s=100, color='#9b59b6')
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(x_column, fontsize=12)
    ax.set_ylabel(y_column, fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_box_plot(
    df: pd.DataFrame,
    value_column: str,
    group_column: Optional[str] = None,
    title: str = "箱线图",
    figsize: tuple = (12, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    try:
        df_clean[value_column] = pd.to_numeric(df_clean[value_column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[value_column])
    
    if group_column:
        df_clean.boxplot(column=value_column, by=group_column, ax=ax)
        ax.set_title(title, fontsize=14, fontweight='bold')
        plt.suptitle('')
    else:
        ax.boxplot(df_clean[value_column].dropna())
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_ylabel(value_column, fontsize=12)
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_heatmap(
    df: pd.DataFrame,
    title: str = "相关性热力图",
    figsize: tuple = (10, 8),
    cmap: str = "YlOrRd"
) -> str:
    numeric_df = df.select_dtypes(include=[np.number])
    correlation_matrix = numeric_df.corr()
    
    fig, ax = plt.subplots(figsize=figsize)
    
    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt='.2f',
        cmap=cmap,
        center=0,
        square=True,
        linewidths=1,
        cbar_kws={"shrink": 0.8},
        ax=ax
    )
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_histogram(
    df: pd.DataFrame,
    column: str,
    bins: int = 20,
    title: str = "直方图",
    color: str = "#2ecc71",
    figsize: tuple = (10, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    try:
        df_clean[column] = pd.to_numeric(df_clean[column], errors='coerce')
    except:
        pass
    
    df_clean = df_clean.dropna(subset=[column])
    
    ax.hist(df_clean[column].dropna(), bins=bins, color=color, edgecolor='black', alpha=0.7)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(column, fontsize=12)
    ax.set_ylabel('频数', fontsize=12)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_multi_line_chart(
    df: pd.DataFrame,
    x_column: str,
    y_columns: List[str],
    title: str = "多折线图",
    figsize: tuple = (12, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    for y_col in y_columns:
        try:
            df_clean[y_col] = pd.to_numeric(df_clean[y_col], errors='coerce')
        except:
            pass
    
    df_clean = df_clean.dropna(subset=y_columns)
    
    colors = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    
    for i, y_col in enumerate(y_columns):
        if y_col in df_clean.columns:
            df_sorted = df_clean.sort_values(x_column)
            ax.plot(df_sorted[x_column], df_sorted[y_col], 
                   marker='o', color=colors[i % len(colors)], 
                   linewidth=2, markersize=6, label=y_col)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(x_column, fontsize=12)
    ax.set_ylabel('数值', fontsize=12)
    ax.legend(loc='best')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def create_stacked_bar_chart(
    df: pd.DataFrame,
    x_column: str,
    y_columns: List[str],
    title: str = "堆叠柱状图",
    figsize: tuple = (12, 6)
) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    
    df_clean = df.copy()
    for y_col in y_columns:
        try:
            df_clean[y_col] = pd.to_numeric(df_clean[y_col], errors='coerce')
        except:
            pass
    
    df_clean = df_clean.dropna(subset=y_columns)
    
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']
    
    grouped = df_clean.groupby(x_column)[y_columns].sum()
    
    bottom = np.zeros(len(grouped))
    for i, col in enumerate(y_columns):
        if col in grouped.columns:
            ax.bar(grouped.index, grouped[col], bottom=bottom, 
                  label=col, color=colors[i % len(colors)])
            bottom += grouped[col].values
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(x_column, fontsize=12)
    ax.set_ylabel('数值', fontsize=12)
    ax.legend(loc='best')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.getvalue()).decode()
    plt.close()
    
    return image_base64

def generate_chart(
    df: pd.DataFrame,
    chart_type: str,
    **kwargs
) -> Dict[str, Any]:
    chart_functions = {
        'bar': create_bar_chart,
        'line': create_line_chart,
        'pie': create_pie_chart,
        'scatter': create_scatter_plot,
        'box': create_box_plot,
        'heatmap': create_heatmap,
        'histogram': create_histogram,
        'multi_line': create_multi_line_chart,
        'stacked_bar': create_stacked_bar_chart
    }
    
    chart_params = {
        'bar': ['x_column', 'y_column', 'title', 'color', 'figsize'],
        'line': ['x_column', 'y_column', 'title', 'color', 'figsize'],
        'pie': ['label_column', 'value_column', 'title', 'figsize'],
        'scatter': ['x_column', 'y_column', 'title', 'color_column', 'figsize'],
        'box': ['value_column', 'group_column', 'title', 'figsize'],
        'heatmap': ['title', 'figsize', 'cmap'],
        'histogram': ['column', 'bins', 'title', 'color', 'figsize'],
        'multi_line': ['x_column', 'y_columns', 'title', 'figsize'],
        'stacked_bar': ['x_column', 'y_columns', 'title', 'figsize']
    }
    
    if chart_type not in chart_functions:
        return {
            'success': False,
            'error': f'不支持的图表类型: {chart_type}。支持的类型: {list(chart_functions.keys())}'
        }
    
    try:
        chart_func = chart_functions[chart_type]
        
        filtered_params = {}
        for param in chart_params.get(chart_type, []):
            if param in kwargs and kwargs[param] is not None:
                filtered_params[param] = kwargs[param]
        
        image_base64 = chart_func(df, **filtered_params)
        
        return {
            'success': True,
            'chart_type': chart_type,
            'image': image_base64,
            'message': f'{chart_type}图表生成成功'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'图表生成失败: {str(e)}'
        }

def get_chart_suggestions(df: pd.DataFrame) -> Dict[str, Any]:
    suggestions = []
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    if len(categorical_cols) > 0 and len(numeric_cols) > 0:
        suggestions.append({
            'chart_type': 'bar',
            'description': '柱状图 - 适合展示不同类别的数值对比',
            'example_params': {
                'x_column': categorical_cols[0],
                'y_column': numeric_cols[0],
                'title': f'{categorical_cols[0]} vs {numeric_cols[0]}'
            }
        })
    
    if len(categorical_cols) > 0 and len(numeric_cols) > 0:
        suggestions.append({
            'chart_type': 'pie',
            'description': '饼图 - 适合展示各类别的占比',
            'example_params': {
                'label_column': categorical_cols[0],
                'value_column': numeric_cols[0],
                'title': f'{categorical_cols[0]} 占比分析'
            }
        })
    
    if len(numeric_cols) >= 2:
        suggestions.append({
            'chart_type': 'scatter',
            'description': '散点图 - 适合展示两个数值变量的关系',
            'example_params': {
                'x_column': numeric_cols[0],
                'y_column': numeric_cols[1],
                'title': f'{numeric_cols[0]} vs {numeric_cols[1]}'
            }
        })
    
    if len(numeric_cols) >= 2:
        suggestions.append({
            'chart_type': 'heatmap',
            'description': '热力图 - 适合展示数值变量之间的相关性',
            'example_params': {
                'title': '相关性分析'
            }
        })
    
    if len(numeric_cols) >= 2:
        suggestions.append({
            'chart_type': 'multi_line',
            'description': '多折线图 - 适合对比多个数值指标',
            'example_params': {
                'x_column': categorical_cols[0] if categorical_cols else df.index.name or 'index',
                'y_columns': numeric_cols[:3],
                'title': '多指标趋势对比'
            }
        })
    
    if len(categorical_cols) >= 1 and len(numeric_cols) >= 2:
        suggestions.append({
            'chart_type': 'stacked_bar',
            'description': '堆叠柱状图 - 适合展示多维度复合分析',
            'example_params': {
                'x_column': categorical_cols[0],
                'y_columns': numeric_cols[:3],
                'title': '堆叠分析'
            }
        })
    
    return {
        'success': True,
        'suggestions': suggestions,
        'numeric_columns': numeric_cols,
        'categorical_columns': categorical_cols
    }
