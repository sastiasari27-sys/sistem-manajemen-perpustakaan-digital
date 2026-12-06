# models/admin.py
class Admin:
    ADMIN_TERDAFTAR = {
        "ADMSAS": "Admin Sastia",
        "ADMHAN": "Admin Rehan",
        "ADMDIK": "Admin Dika",
    }

    def __init__(self, id_admin, nama=None):
        kode = id_admin.strip().upper()
        if kode not in self.ADMIN_TERDAFTAR:
            raise ValueError(
                f"ID Admin '{id_admin}' tidak valid. Hanya diizinkan: "
                f"{', '.join(self.ADMIN_TERDAFTAR.keys())}."
            )
        self.id_admin = kode
        self.nama = nama.strip() if nama and nama.strip() else self.ADMIN_TERDAFTAR[kode]

    @classmethod
    def autentikasi(cls, id_admin):
        kode = id_admin.strip().upper()
        if kode in cls.ADMIN_TERDAFTAR:
            return cls(kode)
        return None

    @classmethod
    def adalah_admin_valid(cls, id_admin):
        return id_admin.strip().upper() in cls.ADMIN_TERDAFTAR

    def to_dict(self):
        return {
            "id_admin": self.id_admin,
            "nama": self.nama,
        }

    def __repr__(self):
        return f"Admin(id_admin={self.id_admin!r}, nama={self.nama!r})"

    def __str__(self):
        return f"[{self.id_admin}] {self.nama}"