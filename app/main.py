'''
    1. Khởi tạo môi trường và kích hoạt môi trường
    2. Cài đặt thư viện
    3. Khởi tạo cấu trúc thư mục cho dự án
    4. Kết nối Database
    5. Tạo router để check health (dự án, database)
'''

from fastapi import FastAPI

from .routers.health import health
from .routers.database import database
from .routers.student import student
from .routers.department import department

app = FastAPI()

app.include_router(health)
app.include_router(database)
app.include_router(student)
app.include_router(department)
