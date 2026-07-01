from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]

# 1. Luồng dữ liệu

# - Client gửi request DELETE /products/{product_id}.
# - Server nhận product_id từ URL.
# - Tìm sản phẩm trong danh sách products.
# - Nếu không tìm thấy thì trả về "Product not found".
# - Nếu sản phẩm đã inactive thì trả về "Product already inactive".
# - Nếu sản phẩm đang active thì cập nhật is_active = False.
# - Trả về thông báo ngừng kinh doanh thành công cùng thông tin sản phẩm.


@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for product in products:

        if product["id"] == product_id:

            if product["is_active"] == False:
                raise HTTPException(
                    status_code=400,
                    detail="Product already inactive"
                )

            product["is_active"] = False

            return {
                "message": "Product discontinued successfully",
                "product": product
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )