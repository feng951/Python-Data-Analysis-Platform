from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes

app = FastAPI(
    title="Python 数据分析平台",
    description="使用 FastAPI 构建的数据分析平台，支持数据上传、清洗、可视化分析，并提供 API 接口。",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含路由
app.include_router(routes.router)

# 健康检查端点
@app.get("/")
def read_root():
    return {"message": "Python 数据分析平台 API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
