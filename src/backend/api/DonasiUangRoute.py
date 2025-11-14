from fastapi import APIRouter
from controllers.DonasiUangManager import DonasiUangManager
from schemas.DonasiUang import *

router = APIRouter(prefix="/donasi-uang", tags=["Donasi Uang"])
manager = DonasiUangManager()

@router.post("/", response_model=DonasiUangResponse)
def buatDonasiUang(data: CreateDonasiUang):
    return manager.addDonasiUang(data.model_dump())

@router.get("/{id_transaksi}", response_model=DonasiUangResponse)
def copyInfoDonasiUang(id_transaksi: int):
    return manager.copyInfoDonasiUang(id_transaksi)

@router.patch("/{id_transaksi}/status")
def updateStatus(id_transaksi: int, body: UpdateStatusDonasiUang):
    return manager.updateStatus(id_transaksi, body.status)

@router.post("/{id_transaksi}/bayar")
def bayarDonasiUang(id_transaksi: int, body: BayarDonasiUang):
    return manager.bayarDonasiUang(id_transaksi, body.metodePembayaran)
