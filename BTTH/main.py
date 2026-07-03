from fastapi import FastAPI, status, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

promo_codes_db = {
    "SUMMER25": {"code": "SUMMER25", "discount_rate": 0.15, "max_budget": 50000000, "is_active": True},
    "WELCOME50": {"code": "WELCOME50", "discount_rate": 0.50, "max_budget": 10000000, "is_active": False}
}

class PromoInternal(BaseModel):
    code: str
    discount_rate: float
    max_budget: int
    is_active: bool

class PromoPublic(BaseModel):
    code: str
    discount_rate: float

@app.exception_handler(HTTPException)
def bo_xu_ly_loi_http_toan_cuc(request: Request, exc: HTTPException):
    cau_truc_loi = {
        "statusCode": exc.status_code,
        "data": None,
        "error": exc.detail,
        "message": exc.detail,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "path": request.url.path
    }
    return JSONResponse(status_code=exc.status_code, content=cau_truc_loi)

@app.get("/promos/{code}", response_model=PromoPublic, status_code=status.HTTP_200_OK)
def tra_cuu_ma_giam_gia(code: str):
    ma_tim_kiem = code.upper()
    
    if ma_tim_kiem not in promo_codes_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Mã giảm giá không tồn tại"
        )
        
    thong_tin_ma = promo_codes_db[ma_tim_kiem]
    
    if not thong_tin_ma["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã giảm giá đã hết hạn sử dụng"
        )
        
    return thong_tin_ma
