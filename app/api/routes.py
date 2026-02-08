from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services import data_service, analysis_service
import pandas as pd
import os

router = APIRouter()

# 数据上传端点
@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # 保存上传的文件
        file_path = os.path.join("uploads", file.filename)
        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())
        
        # 读取文件内容
        df = data_service.read_file(file_path)
        
        # 保存到数据目录
        data_file_path = os.path.join("data", f"{os.path.splitext(file.filename)[0]}.csv")
        df.to_csv(data_file_path, index=False)
        
        return {
            "filename": file.filename,
            "columns": df.columns.tolist(),
            "rows": len(df),
            "message": "文件上传成功"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# 数据清洗端点
@router.post("/clean/{filename}")
async def clean_data(filename: str):
    try:
        # 读取数据文件
        file_path = os.path.join("data", filename)
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="文件不存在")
        
        df = pd.read_csv(file_path)
        
        # 执行数据清洗
        cleaned_df = data_service.clean_data(df)
        
        # 保存清洗后的数据
        cleaned_file_path = os.path.join("data", f"cleaned_{filename}")
        cleaned_df.to_csv(cleaned_file_path, index=False)
        
        return {
            "original_rows": len(df),
            "cleaned_rows": len(cleaned_df),
            "columns": cleaned_df.columns.tolist(),
            "message": "数据清洗成功"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# 数据可视化分析端点
@router.post("/analyze/{filename}")
async def analyze_data(filename: str, analysis_type: str = "basic"):
    try:
        # 读取数据文件
        file_path = os.path.join("data", filename)
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="文件不存在")
        
        df = pd.read_csv(file_path)
        
        # 执行数据分析
        analysis_result = analysis_service.analyze_data(df, analysis_type)
        
        return analysis_result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# 获取数据列表端点
@router.get("/data/list")
async def get_data_list():
    try:
        # 获取数据目录中的文件列表
        files = [f for f in os.listdir("data") if f.endswith(".csv")]
        return {
            "files": files,
            "count": len(files)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# 获取数据详情端点
@router.get("/data/{filename}")
async def get_data_detail(filename: str, limit: int = 10):
    try:
        # 读取数据文件
        file_path = os.path.join("data", filename)
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="文件不存在")
        
        df = pd.read_csv(file_path)
        
        return {
            "filename": filename,
            "columns": df.columns.tolist(),
            "total_rows": len(df),
            "sample_data": df.head(limit).to_dict(orient="records")
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
