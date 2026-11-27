from __future__ import annotations
from fastapi import APIRouter
from pydantic import BaseModel
from app.db import connect, db
from app.services.common import rows
from app.services.startstop import submit_order

router = APIRouter(tags=["启停单"])


class OrderIn(BaseModel):
    pod_id: int
    action: str  # 启动 | 停止
    target_image_id: int | None = None


@router.get("/启停单")
def list_orders():
    with db() as conn:
        return rows(conn.execute("SELECT * FROM start_orders ORDER BY id DESC"))


@router.post("/启停单")
def create_order(body: OrderIn):
    # 启停对砸由信封引擎裁决：同成或整笔退回，让路只有让路闸与停止抢先两臂
    return submit_order(connect, body.pod_id, body.action, body.target_image_id)
