# models/rak.py
class Rak:
    def __init__(self, id_rak, nama_rak, posisi):
        kode = id_rak.strip().upper()
        if not kode:
            raise ValueError("ID Rak tidak boleh kosong.")
        if not nama_rak or not nama_rak.strip():
            raise ValueError("Nama rak tidak boleh kosong.")
        if not posisi or not posisi.strip():
            raise ValueError("Posisi rak tidak boleh kosong.")

        self.id_rak = kode
        self.nama_rak = nama_rak.strip()
        self.posisi = posisi.strip()

    def to_dict(self):
        return {
            "id_rak": self.id_rak,
            "nama_rak": self.nama_rak,
            "posisi": self.posisi,
        }

    def __repr__(self):
        return f"Rak(id_rak={self.id_rak!r}, nama_rak={self.nama_rak!r}, posisi={self.posisi!r})"

    def __str__(self):
        return f"[{self.id_rak}] {self.nama_rak} ({self.posisi})"