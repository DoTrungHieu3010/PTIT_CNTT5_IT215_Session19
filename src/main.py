from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.schemas import (
    WarehouseCreate,
    WarehouseDetailResponse,
    PackageUpdate,
    PackageResponse
)
import app.service as service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Supply Chain Management API")

@app.post(
    "/warehouses",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse_endpoint(
    data: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return service.create_warehouse(db, data)

@app.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_warehouse_detail_endpoint(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return service.get_warehouse_detail(db, warehouse_id)

@app.patch(
    "/packages/{package_id}",
    response_model=PackageResponse,
    status_code=status.HTTP_200_OK
)
def update_package_endpoint(
    package_id: int,
    data: PackageUpdate,
    db: Session = Depends(get_db)
):
    return service.update_package(db, package_id, data)

@app.delete(
    "/waybills/{waybill_id}",
    status_code=status.HTTP_200_OK
)
def delete_waybill_endpoint(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    return service.delete_waybill(db, waybill_id)