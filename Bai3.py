from fastapi import FastAPI, HTTPException
from typing import Optional

# 1. Khởi tạo ứng dụng FastAPI
app = FastAPI()

# Dữ liệu danh sách sản phẩm (Database giả lập)
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

# 2. Tạo API GET /products
@app.get("/products")
def get_products(
    keyword: Optional[str] = None, 
    max_price: Optional[float] = None
):
    """
    API tìm kiếm và lọc danh sách sản phẩm
    """
    # Xử lý bẫy dữ liệu: max_price không được âm
    if max_price is not None and max_price < 0:
        # HTTPException của FastAPI tự động format chuẩn {"detail": "..."}
        raise HTTPException(status_code=400, detail="max_price không được âm")

    # Bắt đầu lọc từ toàn bộ danh sách sản phẩm
    filtered_products = products

    # Xử lý lọc theo keyword (không phân biệt hoa thường)
    if keyword is not None:
        keyword_lower = keyword.lower()
        filtered_products = [
            p for p in filtered_products 
            if keyword_lower in p["name"].lower()
        ]

    # Xử lý lọc theo max_price
    if max_price is not None:
        filtered_products = [
            p for p in filtered_products 
            if p["price"] <= max_price
        ]

    # Trả về kết quả
    return filtered_products