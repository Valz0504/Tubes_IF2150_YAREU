import os
import sys
from datetime import datetime
from pathlib import Path

from sqlmodel import Session, select

current_path = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.abspath(os.path.join(current_path, "..", "src"))
if src_path not in sys.path:
    sys.path.append(src_path)

from database.connection import create_db_and_tables, engine  # noqa: E402
from database.query.pengguna import (  # noqa: E402
    GetPenggunaByEmail,
    InsertPengguna,
)
from database.query.pembeli import (  # noqa: E402
    GetPembeliByEmail,
    InsertPembeli,
)
from database.query.penjual import (  # noqa: E402
    GetPenjualByEmail,
    InsertPenjual,
)
from database.query.donatur import (  # noqa: E402
    GetDonaturByEmail,
    InsertDonatur,
)
from database.query.penerima_donasi import InsertPenerima  # noqa: E402
from database.query.barang import InsertBarang  # noqa: E402
from database.query.barang_donasi import InsertBarangDonasi  # noqa: E402
from database.query.transaksi import InsertTransaksi  # noqa: E402
from database.query.pengiriman import InsertPengiriman  # noqa: E402
from models.models import (  # noqa: E402
    BarangEntity,
    BarangDonasiEntity,
    PenerimaDonasiEntity,
    PengirimanEntity,
    TransaksiEntity,
)


def get_or_create(get_fn, create_fn, data):
    existing = get_fn(data["email"])
    if existing:
        return existing
    return create_fn(data)


def seed_users():
    users = [
        {
            "nama": "Alice Yareu",
            "email": "alice@yareu.test",
            "password": "password123",
            "nomorTelepon": "081234567890",
            "alamat": "Jakarta",
        },
        {
            "nama": "Bob Yareu",
            "email": "bob@yareu.test",
            "password": "password123",
            "nomorTelepon": "081298765432",
            "alamat": "Bandung",
        },
    ]

    seeded = []
    for u in users:
        pengguna = get_or_create(
            GetPenggunaByEmail,
            InsertPengguna,
            {
                "nama": u["nama"],
                "email": u["email"],
                "password": u["password"],
                "nomorTelepon": u["nomorTelepon"],
            },
        )
        pembeli = get_or_create(
            GetPembeliByEmail,
            InsertPembeli,
            {
                "nama": u["nama"],
                "email": u["email"],
                "nomorTelepon": u["nomorTelepon"],
                "alamat": u["alamat"],
            },
        )
        penjual = get_or_create(
            GetPenjualByEmail,
            InsertPenjual,
            {
                "nama": u["nama"],
                "email": u["email"],
                "nomorTelepon": u["nomorTelepon"],
                "alamat": u["alamat"],
            },
        )
        donatur = get_or_create(
            GetDonaturByEmail,
            InsertDonatur,
            {
                "nama": u["nama"],
                "email": u["email"],
                "nomorTelepon": u["nomorTelepon"],
            },
        )
        seeded.append(
            {
                "pengguna": pengguna,
                "pembeli": pembeli,
                "penjual": penjual,
                "donatur": donatur,
            }
        )
    return seeded


def seed_recipients(session: Session):
    assets_dir = Path(src_path) / "views" / "assets" / "ui"
    default_recipient_img = str((assets_dir / "product_sample.jpg").resolve())

    recipients = [
        {
            "nama": "Yayasan Harapan Jaya",
            "email": "harapan@yareu.test",
            "nomorTelepon": "0811111111",
            "alamat": "Jakarta",
            "foto": default_recipient_img,
        },
        {
            "nama": "Komunitas Peduli Bumi",
            "email": "peduli@yareu.test",
            "nomorTelepon": "0812222222",
            "alamat": "Bandung",
            "foto": default_recipient_img,
        },
    ]
    stored = []
    for r in recipients:
        existing = session.exec(
            select(PenerimaDonasiEntity).where(PenerimaDonasiEntity.email == r["email"])
        ).first()
        if existing:
            stored.append(existing)
            continue
        stored.append(InsertPenerima(r))
    return stored


def seed_products(penjual_id: int, session: Session):
    products = [
        {
            "namaBarang": "Jaket Gunung",
            "deskripsi": "Jaket outdoor kondisi 90%",
            "kategori": "Pakaian",
            "idPenjual": penjual_id,
            "harga": 350000,
        },
        {
            "namaBarang": "Laptop Bekas",
            "deskripsi": "i5, RAM 8GB, masih bagus",
            "kategori": "Elektronik",
            "idPenjual": penjual_id,
            "harga": 3500000,
        },
        {
            "namaBarang": "Meja Kayu",
            "deskripsi": "Meja belajar, kokoh",
            "kategori": "Perabot",
            "idPenjual": penjual_id,
            "harga": 500000,
        },
    ]
    stored = []
    for p in products:
        existing = session.exec(
            select(BarangEntity).where(
                BarangEntity.namaBarang == p["namaBarang"],
                BarangEntity.idPenjual == penjual_id,
            )
        ).first()
        if existing:
            stored.append(existing)
            continue
        stored.append(InsertBarang(p))
    return stored


def seed_transactions(pembeli_id: int, barang: BarangEntity, session: Session):
    payload = {
        "idBarang": barang.idBarang,
        "idPembeli": pembeli_id,
        "kuantitas": 1,
        "jumlah": barang.harga or 0,
        "metodePembayaran": "full_payment",
        "status": "confirmed",
        "jenisTransaksi": "jual_beli",
        "tanggal": datetime.now().isoformat(),
        "idDonatur": None,
        "idPenerima": None,
    }
    existing = session.exec(
        select(TransaksiEntity).where(
            TransaksiEntity.idBarang == barang.idBarang,
            TransaksiEntity.idPembeli == pembeli_id,
            TransaksiEntity.jenisTransaksi == "jual_beli",
        )
    ).first()
    if existing:
        return existing
    return InsertTransaksi(payload)


def seed_barang_donasi(donatur_id: int, penerima_id: int, session: Session):
    data = [
        {
            "namaBarang": "Paket Sembako",
            "deskripsi": "Beras, minyak, mie instan",
            "kategori": "Kebutuhan Pokok",
            "idDonatur": donatur_id,
            "idPenerima": penerima_id,
            "status": "pending",
            "caraPengiriman": "kurir",
        },
        {
            "namaBarang": "Paket Pakaian Hangat",
            "deskripsi": "Jaket, selimut, dan kaus kaki baru",
            "kategori": "Pakaian",
            "idDonatur": donatur_id,
            "idPenerima": penerima_id,
            "status": "pending",
            "caraPengiriman": "kurir",
        },
    ]

    stored = []
    for item in data:
        existing = session.exec(
            select(BarangDonasiEntity).where(
                BarangDonasiEntity.namaBarang == item["namaBarang"],
                BarangDonasiEntity.idDonatur == donatur_id,
                BarangDonasiEntity.idPenerima == penerima_id,
            )
        ).first()
        if existing:
            stored.append(existing)
            continue
        stored.append(InsertBarangDonasi(item))
    return stored


def seed_pengiriman(transaksi: TransaksiEntity, session: Session, alamat: str, detail: str, kota: str):
    payload = {
        "idTransaksi": transaksi.idTransaksi,
        "alamat": alamat,
        "detailAlamat": detail,
        "kota": kota,
        "metodePengiriman": "kurir",
        "status": "pending",
    }
    existing = session.exec(
        select(PengirimanEntity).where(
            PengirimanEntity.idTransaksi == transaksi.idTransaksi
        )
    ).first()
    if existing:
        return existing
    return InsertPengiriman(payload)


def seed_donation_transaction(donatur_id: int, penerima_id: int, session: Session):
    payload = {
        "idBarang": None,
        "idPembeli": None,
        "kuantitas": 1,
        "jumlah": 0,
        "metodePembayaran": None,
        "status": "confirmed",
        "jenisTransaksi": "donasi_barang",
        "tanggal": datetime.now().isoformat(),
        "idDonatur": donatur_id,
        "idPenerima": penerima_id,
    }
    existing = session.exec(
        select(TransaksiEntity).where(
            TransaksiEntity.idDonatur == donatur_id,
            TransaksiEntity.idPenerima == penerima_id,
            TransaksiEntity.jenisTransaksi == "donasi_barang",
        )
    ).first()
    if existing:
        return existing
    return InsertTransaksi(payload)


def seed_cash_donation(donatur_id: int, penerima_id: int, jumlah: int, metode: str, session: Session):
    payload = {
        "idBarang": None,
        "idPembeli": None,
        "idDonatur": donatur_id,
        "idPenerima": penerima_id,
        "jumlah": jumlah,
        "kuantitas": 1,
        "metodePembayaran": metode,
        "status": "confirmed",
        "jenisTransaksi": "donasi_uang",
        "tanggal": datetime.now().isoformat(),
    }
    existing = session.exec(
        select(TransaksiEntity).where(
            TransaksiEntity.idDonatur == donatur_id,
            TransaksiEntity.idPenerima == penerima_id,
            TransaksiEntity.jenisTransaksi == "donasi_uang",
        )
    ).first()
    if existing:
        return existing
    return InsertTransaksi(payload)


def main():
    create_db_and_tables()

    seeded_users = seed_users()

    with Session(engine) as session:
        recipients = seed_recipients(session)

        penjual_id = seeded_users[0]["penjual"].idPenjual
        pembeli_id = seeded_users[1]["pembeli"].idPembeli if len(seeded_users) > 1 else seeded_users[0]["pembeli"].idPembeli
        donatur_id = seeded_users[0]["donatur"].idDonatur
        penerima_id = recipients[0].idPenerima

        products = seed_products(penjual_id, session)
        transaksi_jual = seed_transactions(pembeli_id, products[0], session)
        if transaksi_jual:
            seed_pengiriman(
                transaksi_jual,
                session,
                alamat="Jalan Sudirman No.1",
                detail="Gedung A, Lantai 2",
                kota="Jakarta",
            )

        seed_barang_donasi(donatur_id, penerima_id, session)
        transaksi_donasi = seed_donation_transaction(donatur_id, penerima_id, session)
        if transaksi_donasi:
            seed_pengiriman(
                transaksi_donasi,
                session,
                alamat=recipients[0].alamat or "Alamat penerima belum diisi",
                detail="Untuk penerima donasi",
                kota="Jakarta",
            )

        seed_cash_donation(donatur_id, penerima_id, 250000, "Gopay", session)

    print("Seeding completed.")


if __name__ == "__main__":
    main()
