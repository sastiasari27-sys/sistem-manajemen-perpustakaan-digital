# models/anggota.py
class Anggota:
    ATURAN_KATEGORI = {
        "DSN": {
            "kategori": "Dosen",
            "maks_hari_pinjam": 14,
            "maks_buku_pinjam": 5,
            "tarif_denda_harian": 500,
        },
        "GRU": {
            "kategori": "Guru",
            "maks_hari_pinjam": 10,
            "maks_buku_pinjam": 4,
            "tarif_denda_harian": 750,
        },
        "MHS": {
            "kategori": "Mahasiswa",
            "maks_hari_pinjam": 7,
            "maks_buku_pinjam": 3,
            "tarif_denda_harian": 1000,
        },
        "SSW": {
            "kategori": "Siswa",
            "maks_hari_pinjam": 7,
            "maks_buku_pinjam": 2,
            "tarif_denda_harian": 1000,
        },
        "PKJ": {
            "kategori": "Pekerja",
            "maks_hari_pinjam": 7,
            "maks_buku_pinjam": 2,
            "tarif_denda_harian": 1500,
        },
        "UMM": {
            "kategori": "Umum",
            "maks_hari_pinjam": 5,
            "maks_buku_pinjam": 2,
            "tarif_denda_harian": 2000,
        },
    }

    def __init__(
        self,
        id_anggota,
        nama,
        kontak,
        jumlah_pinjaman_aktif=0,
    ):
        kode = id_anggota.strip().upper()
        if "-" not in kode:
            raise ValueError("Format ID Anggota harus menggunakan prefix, contoh: MHS-001.")
        prefix = kode.split("-", 1)[0]
        if prefix not in self.ATURAN_KATEGORI:
            raise ValueError(
                f"Prefix '{prefix}' tidak dikenali. Gunakan: {', '.join(self.ATURAN_KATEGORI.keys())}."
            )
        if not nama or not nama.strip():
            raise ValueError("Nama anggota tidak boleh kosong.")
        if jumlah_pinjaman_aktif < 0:
            raise ValueError("Jumlah pinjaman aktif tidak boleh negatif.")

        aturan = self.ATURAN_KATEGORI[prefix]
        self.id_anggota = kode
        self.nama = nama.strip()
        self.kontak = kontak.strip()
        self.kategori = aturan["kategori"]
        self.maks_hari_pinjam = aturan["maks_hari_pinjam"]
        self.maks_buku_pinjam = aturan["maks_buku_pinjam"]
        self.tarif_denda_harian = aturan["tarif_denda_harian"]
        self.jumlah_pinjaman_aktif = jumlah_pinjaman_aktif

    @classmethod
    def deteksi_aturan(cls, id_anggota):
        kode = id_anggota.strip().upper()
        prefix = kode.split("-", 1)[0] if "-" in kode else ""
        if prefix not in cls.ATURAN_KATEGORI:
            raise ValueError(f"Prefix ID Anggota '{id_anggota}' tidak valid.")
        return cls.ATURAN_KATEGORI[prefix].copy()

    def bisa_meminjam(self):
        return self.jumlah_pinjaman_aktif < self.maks_buku_pinjam

    def tambah_pinjaman_aktif(self):
        if not self.bisa_meminjam():
            raise ValueError(
                f"Anggota {self.id_anggota} sudah mencapai batas maksimal {self.maks_buku_pinjam} buku."
            )
        self.jumlah_pinjaman_aktif += 1

    def kurangi_pinjaman_aktif(self):
        if self.jumlah_pinjaman_aktif > 0:
            self.jumlah_pinjaman_aktif -= 1

    def to_dict(self):
        return {
            "id_anggota": self.id_anggota,
            "nama": self.nama,
            "kontak": self.kontak,
            "kategori": self.kategori,
            "maks_hari_pinjam": self.maks_hari_pinjam,
            "maks_buku_pinjam": self.maks_buku_pinjam,
            "tarif_denda_harian": self.tarif_denda_harian,
            "jumlah_pinjaman_aktif": self.jumlah_pinjaman_aktif,
        }

    def __repr__(self):
        return (
            f"Anggota(id_anggota={self.id_anggota!r}, nama={self.nama!r}, "
            f"kategori={self.kategori!r}, aktif={self.jumlah_pinjaman_aktif})"
        )

    def __str__(self):
        return (
            f"[{self.id_anggota}] {self.nama} ({self.kategori}) | "
            f"Pinjam: {self.jumlah_pinjaman_aktif}/{self.maks_buku_pinjam} | "
            f"Maks: {self.maks_hari_pinjam} hari | Denda: Rp{self.tarif_denda_harian}/hari"
        )