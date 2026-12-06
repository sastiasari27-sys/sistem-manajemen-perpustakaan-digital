# models/transaksi.py
from datetime import date, datetime, timedelta


def _parse_tanggal(nilai):
    if isinstance(nilai, datetime):
        return nilai.date()
    if isinstance(nilai, date):
        return nilai
    return datetime.strptime(nilai.strip(), "%Y-%m-%d").date()


class Transaksi:
    def __init__(
        self,
        id_transaksi,
        id_anggota,
        id_buku,
        tanggal_pinjam,
        maks_hari_pinjam,
        tarif_denda_harian,
        tanggal_kembali=None,
        status="Dipinjam",
        jumlah_perpanjangan=0,
    ):
        kode = id_transaksi.strip().upper()
        if not kode:
            raise ValueError("ID Transaksi tidak boleh kosong.")

        tgl_pinjam = _parse_tanggal(tanggal_pinjam)
        self.id_transaksi = kode
        self.id_anggota = id_anggota.strip().upper()
        self.id_buku = id_buku.strip().upper()
        self.tanggal_pinjam = tgl_pinjam
        self.maks_hari_pinjam = int(maks_hari_pinjam)
        self.batas_kembali = tgl_pinjam + timedelta(days=self.maks_hari_pinjam)
        self.tarif_denda_harian = int(tarif_denda_harian)
        self.tanggal_kembali = _parse_tanggal(tanggal_kembali) if tanggal_kembali else None
        self.status = status
        self.jumlah_perpanjangan = int(jumlah_perpanjangan)
        self.hari_terlambat = 0
        self.total_denda = 0

        if self.tanggal_kembali is not None:
            self.hitung_denda(self.tanggal_kembali)

    def cek_terlambat(self, tanggal_acuan=None):
        acuan = (
            self.tanggal_kembali
            if self.tanggal_kembali is not None
            else (_parse_tanggal(tanggal_acuan) if tanggal_acuan else date.today())
        )
        return acuan > self.batas_kembali

    def hitung_denda(self, tanggal_acuan=None):
        acuan = (
            self.tanggal_kembali
            if self.tanggal_kembali is not None
            else (_parse_tanggal(tanggal_acuan) if tanggal_acuan else date.today())
        )
        selisih = (acuan - self.batas_kembali).days
        hari = selisih if selisih > 0 else 0
        denda = hari * self.tarif_denda_harian
        self.hari_terlambat = hari
        self.total_denda = denda
        return hari, denda

    def perpanjang(self, tambahan_hari=3, maks_perpanjangan=1):
        if self.status != "Dipinjam":
            raise ValueError("Hanya transaksi aktif yang dapat diperpanjang.")
        if self.jumlah_perpanjangan >= maks_perpanjangan:
            raise ValueError("Batas maksimal perpanjangan sudah tercapai.")
        if self.cek_terlambat():
            raise ValueError("Peminjaman yang sudah melewati batas waktu tidak dapat diperpanjang.")

        self.batas_kembali += timedelta(days=int(tambahan_hari))
        self.jumlah_perpanjangan += 1
        return self.batas_kembali

    def selesaikan_pengembalian(self, tanggal_dikembalikan=None):
        if self.status == "Dikembalikan":
            raise ValueError(f"Transaksi {self.id_transaksi} sudah dikembalikan sebelumnya.")
        tgl_kembali = _parse_tanggal(tanggal_dikembalikan) if tanggal_dikembalikan else date.today()
        self.tanggal_kembali = tgl_kembali
        self.hitung_denda(tgl_kembali)
        self.status = "Dikembalikan"
        return self.total_denda

    def to_dict(self):
        return {
            "id_transaksi": self.id_transaksi,
            "id_anggota": self.id_anggota,
            "id_buku": self.id_buku,
            "tanggal_pinjam": self.tanggal_pinjam.isoformat(),
            "batas_kembali": self.batas_kembali.isoformat(),
            "tanggal_kembali": self.tanggal_kembali.isoformat() if self.tanggal_kembali else None,
            "status": self.status,
            "tarif_denda_harian": self.tarif_denda_harian,
            "hari_terlambat": self.hari_terlambat,
            "total_denda": self.total_denda,
        }

    def __repr__(self):
        return (
            f"Transaksi(id_transaksi={self.id_transaksi!r}, id_anggota={self.id_anggota!r}, "
            f"id_buku={self.id_buku!r}, status={self.status!r})"
        )

    def __str__(self):
        kembali_str = self.tanggal_kembali.isoformat() if self.tanggal_kembali else "-"
        return (
            f"[{self.id_transaksi}] Anggota: {self.id_anggota} | Buku: {self.id_buku} | "
            f"Pinjam: {self.tanggal_pinjam} | Batas: {self.batas_kembali} | "
            f"Kembali: {kembali_str} | Status: {self.status} | Denda: Rp{self.total_denda}"
        )