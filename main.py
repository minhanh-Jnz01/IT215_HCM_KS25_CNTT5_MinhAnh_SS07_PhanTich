"""
========================================
PHẦN 1. PHÂN TÍCH & ĐỀ XUẤT ĐA GIẢI PHÁP
========================================

1. Phân tích Input/Output

Input:
- API: GET /orders/{order_id}/payment
- order_id: int

Output:
- Thành công:
    + HTTP 200
    + Trả về thông tin thanh toán của đơn hàng.
- Thất bại:
    + HTTP 404 nếu không tồn tại order_id.
    + HTTP 500 nếu xảy ra lỗi hệ thống.


2. Giải pháp 1: Dùng List

orders_list = [
    {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
]

Cách tìm kiếm:
- Duyệt từng phần tử trong danh sách.
- Nếu id trùng với order_id thì trả về kết quả.

Ưu điểm:
- Đơn giản.
- Dễ hiểu.

Nhược điểm:
- Phải duyệt toàn bộ danh sách.
- Tốc độ chậm khi dữ liệu lớn.


3. Giải pháp 2: Dùng Dict

orders = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}

Cách tìm kiếm:
- Tra cứu trực tiếp theo Key bằng orders.get(order_id).

Ưu điểm:
- Tìm kiếm rất nhanh.
- Phù hợp dữ liệu lớn.

Nhược điểm:
- Tốn bộ nhớ hơn List.


========================================
PHẦN 2. SO SÁNH & LỰA CHỌN GIẢI PHÁP
========================================

Tiêu chí                List                Dict
---------------------------------------------------------
Tốc độ tìm kiếm         O(n)                O(1)

Bộ nhớ                  Ít                  Nhiều hơn

Độ dễ hiểu              Dễ                  Dễ

Khả năng bảo trì        Trung bình          Tốt

Dữ liệu lớn             Không phù hợp       Phù hợp


Kết luận:

Chọn Dict vì:
- Tra cứu nhanh O(1).
- Giảm thời gian phản hồi API.
- Phù hợp hệ thống có hàng vạn đơn hàng.


========================================
PHẦN 3. TRIỂN KHAI CODE
========================================
"""

from fastapi import FastAPI, HTTPException

app = FastAPI()

orders = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}


@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        if order_id not in orders:
            raise HTTPException(
                status_code=404,
                detail="Order not found."
            )

        return orders[order_id]

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Internal server error."
        )