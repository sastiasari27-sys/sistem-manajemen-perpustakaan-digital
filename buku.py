# models/buku.py
class Buku:
    def __init__(
        self,
        id_buku,
        judul,
        penulis,
        kategori,
        tahun_terbit,
        id_rak,
        stok_total=1,
        stok_tersedia=None,
    ):
        kode = id_buku.strip().upper()
        if not kode:
            raise ValueError("ID Buku tidak boleh kosong.")
        if not judul or not judul.strip():
            raise ValueError("Judul buku tidak boleh kosong.")
        if stok_total < 0:
            raise ValueError("Stok total tidak boleh negatif.")

        tersedia = stok_total if stok_tersedia is None else stok_tersedia
        if tersedia < 0 or tersedia > stok_total:
            raise ValueError("Stok tersedia harus berada di antara 0 dan stok total.")

        self.id_buku = kode
        self.judul = judul.strip()
        self.penulis = penulis.strip()
        self.kategori = kategori.strip()
        self.tahun_terbit = int(tahun_terbit)
        self.id_rak = id_rak.strip().upper()
        self.stok_total = int(stok_total)
        self.stok_tersedia = int(tersedia)

    @property
    def stok_tidak_tersedia(self):
        return self.stok_total - self.stok_tersedia

    def tersedia(self):
        return self.stok_tersedia > 0

    def pesan_ketersediaan(self):
        if self.stok_tersedia == 0:
            return f"Stok buku '{self.judul}' ({self.id_buku}) di perpustakaan ini kosong."
        return f"Tersedia {self.stok_tersedia} dari {self.stok_total} eksemplar."

    def pinjam_satu(self):
        if self.stok_tersedia <= 0:
            raise ValueError(f"Stok buku {self.id_buku} di perpustakaan ini kosong.")
        self.stok_tersedia -= 1

    def kembalikan_satu(self):
        if self.stok_tersedia >= self.stok_total:
            raise ValueError(f"Stok tersedia buku {self.id_buku} sudah penuh.")
        self.stok_tersedia += 1

    def to_dict(self):
        return {
            "id_buku": self.id_buku,
            "judul": self.judul,
            "penulis": self.penulis,
            "kategori": self.kategori,
            "tahun_terbit": self.tahun_terbit,
            "id_rak": self.id_rak,
            "stok_total": self.stok_total,
            "stok_tersedia": self.stok_tersedia,
            "stok_tidak_tersedia": self.stok_tidak_tersedia,
        }

    def __repr__(self):
        return (
            f"Buku(id_buku={self.id_buku!r}, judul={self.judul!r}, "
            f"stok={self.stok_tersedia}/{self.stok_total})"
        )

    def __str__(self):
        status = (
            "STOK KOSONG"
            if self.stok_tersedia == 0
            else f"Tersedia: {self.stok_tersedia}/{self.stok_total} (Dipinjam: {self.stok_tidak_tersedia})"
        )
        return (
            f"[{self.id_buku}] {self.judul} - {self.penulis} ({self.tahun_terbit}) | "
            f"Kategori: {self.kategori} | Rak: {self.id_rak} | {status}"
        )