# models/aksi.py
from datetime import datetime


class Aksi:
    def __init__(
        self,
        id_aksi,
        tipe_aksi,
        target_id,
        id_admin=None,
        snapshot_data=None,
        keterangan="",
        waktu_aksi=None,
    ):
        self.id_aksi = id_aksi.strip().upper()
        self.tipe_aksi = tipe_aksi.strip().upper()
        self.target_id = target_id.strip().upper()
        bersih_admin = id_admin.strip().upper() if isinstance(id_admin, str) else ""
        self.id_admin = bersih_admin if bersih_admin else "-"
        self.snapshot_data = snapshot_data
        self.keterangan = keterangan.strip()
        self.waktu_aksi = waktu_aksi or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id_aksi": self.id_aksi,
            "tipe_aksi": self.tipe_aksi,
            "target_id": self.target_id,
            "id_admin": self.id_admin,
            "keterangan": self.keterangan,
            "waktu_aksi": self.waktu_aksi,
        }

    def __repr__(self):
        return (
            f"Aksi(id_aksi={self.id_aksi!r}, tipe_aksi={self.tipe_aksi!r}, "
            f"target_id={self.target_id!r})"
        )

    def __str__(self):
        return (
            f"[{self.id_aksi}] {self.tipe_aksi} | Target: {self.target_id} | "
            f"Admin: {self.id_admin} | {self.waktu_aksi} ({self.keterangan})"
        )