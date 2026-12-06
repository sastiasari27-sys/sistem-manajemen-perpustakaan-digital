# models/antrean_item.py
from datetime import datetime


class AntreanItem:
    def __init__(
        self,
        id_antrean,
        id_anggota,
        id_buku,
        waktu_daftar=None,
    ):
        kode_antrean = id_antrean.strip().upper()
        kode_anggota = id_anggota.strip().upper()
        kode_buku = id_buku.strip().upper()

        if not kode_antrean:
            raise ValueError("ID Antrean tidak boleh kosong.")
        if not kode_anggota:
            raise ValueError("ID Anggota tidak boleh kosong.")
        if not kode_buku:
            raise ValueError("ID Buku tidak boleh kosong.")

        self.id_antrean = kode_antrean
        self.id_anggota = kode_anggota
        self.id_buku = kode_buku
        self.waktu_daftar = waktu_daftar or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id_antrean": self.id_antrean,
            "id_anggota": self.id_anggota,
            "id_buku": self.id_buku,
            "waktu_daftar": self.waktu_daftar,
        }

    def __repr__(self):
        return (
            f"AntreanItem(id_antrean={self.id_antrean!r}, id_anggota={self.id_anggota!r}, "
            f"id_buku={self.id_buku!r})"
        )

    def __str__(self):
        return (
            f"[{self.id_antrean}] Anggota: {self.id_anggota} -> Buku: {self.id_buku} "
            f"(Daftar: {self.waktu_daftar})"
        )