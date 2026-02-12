from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
 #這是用來處理 CORS（跨來源資源共用） 的工具，非常重要，
#否則你的前端（如 React 或 Vue）可能會連不上後端。

app = FastAPI()

# 允許前端跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # 允許哪些網域訪問？ ["*"] 代表「所有人」
    allow_credentials=True, # 是否允許傳送 Cookie 或認證資訊
    allow_methods=["*"],    # 允許哪些 HTTP 方法（GET, POST, PUT...）
    allow_headers=["*"],    # 允許哪些 HTTP 標頭
)

@app.get("/")
def read_root():
    return {"message": "Backend is running"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello {name}, from FastAPI!"}