from sqlmodel import SQLModel, Field
from typing import Optional

class PenggunaEntity(SQLModel, table=True):
    idPengguna: Optional[int] = Field(default=None, primary_key=True)
    nama: str
    email: str
    password: str
    nomorTelepon: Optional[str] = None

class DonaturEntity(SQLModel, table=True):
    idDonatur: Optional[int] = Field(default=None, primary_key=True)
    nama: str
    email: Optional[str] = None
    nomorTelepon: Optional[str] = None
    alamat: Optional[str] = None

class PenerimaDonasiEntity(SQLModel, table=True):
    idPenerima: Optional[int] = Field(default=None, primary_key=True)
    nama: str
    email: Optional[str] = None
    nomorTelepon: Optional[str] = None
    alamat: Optional[str] = None

class PenjualEntity(SQLModel, table=True):
    idPenjual: Optional[int] = Field(default=None, primary_key=True)
    nama: str
    email: Optional[str] = None
    nomorTelepon: Optional[str] = None
    alamat: Optional[str] = None

class PembeliEntity(SQLModel, table=True):
    idPembeli: Optional[int] = Field(default=None, primary_key=True)
    nama: str
    email: Optional[str] = None
    nomorTelepon: Optional[str] = None
    alamat: Optional[str] = None

class BarangEntity(SQLModel, table=True):
    idBarang: Optional[int] = Field(default=None, primary_key=True)
    namaBarang: str
    deskripsi: Optional[str] = None
    kategori: Optional[str] = None
    foto: Optional[str] = None
    video: Optional[str] = None
    idPenjual: Optional[int] = Field(
        default=None,
        foreign_key="penjual_entity.idPenjual"
    )
    harga: Optional[int] = None

class BarangDonasiEntity(SQLModel, table=True):
    idBarangDonasi: Optional[int] = Field(default=None, primary_key=True)
    namaBarang: str
    deskripsi: Optional[str] = None
    kategori: Optional[str] = None
    idDonatur: Optional[int] = Field(
        default=None,
        foreign_key="donatur_entity.idDonatur"
    )
    idPenerima: Optional[int] = Field(
        default=None,
        foreign_key="penerima_donasi_entity.idPenerima"
    )
    status: str = "pending"
    caraPengiriman: Optional[str] = None

class TransaksiEntity(SQLModel, table=True):
    idTransaksi: Optional[int] = Field(default=None, primary_key=True)
    idBarang: Optional[int] = Field(
        default=None,
        foreign_key="barang_entity.idBarang"
    )
    idPembeli: Optional[int] = Field(
        default=None,
        foreign_key="pembeli_entity.idPembeli"
    )
    qty: Optional[int] = None
    metodePembayaran: Optional[str] = None
    status: str = "pending"
