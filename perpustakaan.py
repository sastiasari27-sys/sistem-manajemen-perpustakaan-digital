# perpustakaan.py
from datetime import date
from generator import (
    buat_data_admin,
    buat_data_anggota,
    buat_data_antrean,
    buat_data_buku,
    buat_data_rak,
    buat_data_transaksi,
    buat_rute_rak,
)
from models.aksi import Aksi
from models.anggota import Anggota
from models.antrean_item import AntreanItem
from models.buku import Buku
from models.rak import Rak
from models.transaksi import Transaksi
from structures.bst import BST
from structures.dynamic_array import DynamicArray
from structures.graph import GraphLokasiRak
from structures.hash_table import HashTable
from structures.linked_list import LinkedList
from structures.queue import QueueAntrean
from structures.stack import StackAksi


class Perpustakaan:
    def __init__(self, hari_acuan=None):
        self.hari_acuan = hari_acuan or date.today()
        self.admin_aktif = None
        self._counter_transaksi = 0
        self._counter_antrean = 0
        self._counter_aksi = 0

        self.daftar_admin = HashTable()
        self.daftar_rak = HashTable()
        self.daftar_buku = HashTable()
        self.daftar_anggota = HashTable()
        self.daftar_transaksi = HashTable()

        self.katalog_array = DynamicArray()
        self.indeks_judul_bst = BST()
        self.riwayat_transaksi_ll = LinkedList()
        self.stack_aksi = StackAksi()
        self.antrean_pinjam = QueueAntrean()
        self.peta_rak = GraphLokasiRak()

        self._muat_data_awal()

    def _muat_data_awal(self):
        for admin in buat_data_admin():
            self.daftar_admin.put(admin.id_admin, admin)

        for rak in buat_data_rak():
            self.daftar_rak.put(rak.id_rak, rak)

        for buku in buat_data_buku():
            self.daftar_buku.put(buku.id_buku, buku)
            self.katalog_array.append(buku)
            self.indeks_judul_bst.insert(buku.judul, buku)

        for anggota in buat_data_anggota():
            self.daftar_anggota.put(anggota.id_anggota, anggota)

        for trx in buat_data_transaksi(self.hari_acuan):
            self.daftar_transaksi.put(trx.id_transaksi, trx)
            self.riwayat_transaksi_ll.tambah_akhir(trx)
            angka = self._ekstrak_nomor(trx.id_transaksi)
            if angka > self._counter_transaksi:
                self._counter_transaksi = angka

        for antrean in buat_data_antrean():
            self.antrean_pinjam.enqueue(antrean)
            angka = self._ekstrak_nomor(antrean.id_antrean)
            if angka > self._counter_antrean:
                self._counter_antrean = angka

        buat_rute_rak(self.peta_rak)

    def _ekstrak_nomor(self, kode):
        bagian = str(kode).split("-")[-1]
        return int(bagian) if bagian.isdigit() else 0

    def _buat_id_transaksi(self):
        self._counter_transaksi += 1
        return f"TRX-{self._counter_transaksi:03d}"

    def _buat_id_antrean(self):
        self._counter_antrean += 1
        return f"ANT-{self._counter_antrean:03d}"

    def _buat_id_aksi(self):
        self._counter_aksi += 1
        return f"AKS-{self._counter_aksi:03d}"

    def login_admin(self, id_admin):
        admin = self.daftar_admin.get(str(id_admin).strip().upper())
        if admin is None:
            raise ValueError(f"Admin '{id_admin}' tidak ditemukan atau tidak terdaftar.")
        self.admin_aktif = admin
        return admin

    def logout_admin(self):
        admin_lama = self.admin_aktif
        self.admin_aktif = None
        return admin_lama

    def _pastikan_admin_login(self):
        if self.admin_aktif is None:
            raise PermissionError("Silakan login admin terlebih dahulu.")

    def _catat_aksi(self, tipe_aksi, target_id, snapshot_data=None, keterangan=""):
        id_admin = self.admin_aktif.id_admin if self.admin_aktif else None
        aksi = Aksi(
            id_aksi=self._buat_id_aksi(),
            tipe_aksi=tipe_aksi,
            target_id=target_id,
            id_admin=id_admin,
            snapshot_data=snapshot_data,
            keterangan=keterangan,
        )
        self.stack_aksi.push(aksi)
        return aksi

    def tambah_buku(self, id_buku, judul, penulis, kategori, tahun_terbit, id_rak, stok_total=1):
        self._pastikan_admin_login()
        kode_buku = str(id_buku).strip().upper()
        kode_rak = str(id_rak).strip().upper()

        if self.daftar_buku.contains(kode_buku):
            raise ValueError(f"Buku dengan ID '{kode_buku}' sudah terdaftar.")
        if not self.daftar_rak.contains(kode_rak):
            raise ValueError(f"Rak dengan ID '{kode_rak}' tidak ditemukan.")

        buku = Buku(
            id_buku=kode_buku,
            judul=judul,
            penulis=penulis,
            kategori=kategori,
            tahun_terbit=tahun_terbit,
            id_rak=kode_rak,
            stok_total=stok_total,
            stok_tersedia=stok_total,
        )
        self.daftar_buku.put(buku.id_buku, buku)
        self.katalog_array.append(buku)
        self.indeks_judul_bst.insert(buku.judul, buku)

        self._catat_aksi(
            tipe_aksi="TAMBAH_BUKU",
            target_id=buku.id_buku,
            snapshot_data={"id_buku": buku.id_buku},
            keterangan=f"Tambah buku '{buku.judul}'",
        )
        return buku

    def hapus_buku(self, id_buku):
        self._pastikan_admin_login()
        kode_buku = str(id_buku).strip().upper()
        buku = self.daftar_buku.get(kode_buku)
        if buku is None:
            raise ValueError(f"Buku dengan ID '{kode_buku}' tidak ditemukan.")
        if buku.stok_tidak_tersedia > 0:
            raise ValueError(f"Buku '{kode_buku}' masih memiliki pinjaman aktif.")

        snapshot = buku.to_dict()
        self.daftar_buku.delete(kode_buku)
        self.katalog_array.hapus(buku)
        self.indeks_judul_bst.delete(buku.judul)

        self._catat_aksi(
            tipe_aksi="HAPUS_BUKU",
            target_id=kode_buku,
            snapshot_data=snapshot,
            keterangan=f"Hapus buku '{buku.judul}'",
        )
        return buku

    def tambah_anggota(self, id_anggota, nama, kontak):
        self._pastikan_admin_login()
        kode = str(id_anggota).strip().upper()
        if self.daftar_anggota.contains(kode):
            raise ValueError(f"Anggota dengan ID '{kode}' sudah terdaftar.")

        anggota = Anggota(id_anggota=kode, nama=nama, kontak=kontak)
        self.daftar_anggota.put(anggota.id_anggota, anggota)
        self._catat_aksi(
            tipe_aksi="TAMBAH_ANGGOTA",
            target_id=anggota.id_anggota,
            snapshot_data={"id_anggota": anggota.id_anggota},
            keterangan=f"Tambah anggota '{anggota.nama}'",
        )
        return anggota

    def tambah_rak(self, id_rak, nama_rak, posisi, tetangga_rute=None):
        self._pastikan_admin_login()
        kode_rak = str(id_rak).strip().upper()
        if self.daftar_rak.contains(kode_rak):
            raise ValueError(f"Rak dengan ID '{kode_rak}' sudah terdaftar.")

        rak = Rak(id_rak=kode_rak, nama_rak=nama_rak, posisi=posisi)
        self.daftar_rak.put(rak.id_rak, rak)
        self.peta_rak.tambah_node(rak.id_rak)

        if tetangga_rute:
            for tujuan, bobot in tetangga_rute:
                self.peta_rak.tambah_edge(rak.id_rak, tujuan, bobot)

        self._catat_aksi(
            tipe_aksi="TAMBAH_RAK",
            target_id=rak.id_rak,
            snapshot_data={"id_rak": rak.id_rak},
            keterangan=f"Tambah rak '{rak.nama_rak}'",
        )
        return rak

    def daftar_antrean_pinjam(self, id_anggota, id_buku):
        kode_anggota = str(id_anggota).strip().upper()
        kode_buku = str(id_buku).strip().upper()

        anggota = self.daftar_anggota.get(kode_anggota)
        if anggota is None:
            raise ValueError(f"Anggota '{kode_anggota}' tidak ditemukan.")

        buku = self.daftar_buku.get(kode_buku)
        if buku is None:
            raise ValueError(f"Buku '{kode_buku}' tidak ditemukan.")

        antrean = AntreanItem(
            id_antrean=self._buat_id_antrean(),
            id_anggota=kode_anggota,
            id_buku=kode_buku,
        )
        self.antrean_pinjam.enqueue(antrean)
        return antrean

    def proses_antrean_berikutnya(self):
        self._pastikan_admin_login()
        if self.antrean_pinjam.is_empty():
            raise ValueError("Tidak ada antrean peminjaman yang menunggu.")

        antrean = self.antrean_pinjam.dequeue()
        return self.pinjam_buku(antrean.id_anggota, antrean.id_buku)

    def pinjam_buku(self, id_anggota, id_buku, tanggal_pinjam=None):
        kode_anggota = str(id_anggota).strip().upper()
        kode_buku = str(id_buku).strip().upper()

        anggota = self.daftar_anggota.get(kode_anggota)
        if anggota is None:
            raise ValueError(f"Anggota '{kode_anggota}' tidak ditemukan.")

        buku = self.daftar_buku.get(kode_buku)
        if buku is None:
            raise ValueError(f"Buku '{kode_buku}' tidak ditemukan.")

        if not anggota.bisa_meminjam():
            raise ValueError(
                f"Anggota {anggota.id_anggota} telah mencapai batas pinjaman ({anggota.maks_buku_pinjam} buku)."
            )

        if not buku.tersedia():
            antrean = self.daftar_antrean_pinjam(kode_anggota, kode_buku)
            raise ValueError(
                f"{buku.pesan_ketersediaan()} Anggota dimasukkan ke antrean {antrean.id_antrean}."
            )

        tgl = tanggal_pinjam or self.hari_acuan.isoformat()
        transaksi = Transaksi(
            id_transaksi=self._buat_id_transaksi(),
            id_anggota=anggota.id_anggota,
            id_buku=buku.id_buku,
            tanggal_pinjam=tgl,
            maks_hari_pinjam=anggota.maks_hari_pinjam,
            tarif_denda_harian=anggota.tarif_denda_harian,
            status="Dipinjam",
        )

        buku.pinjam_satu()
        anggota.tambah_pinjaman_aktif()
        self.daftar_transaksi.put(transaksi.id_transaksi, transaksi)
        self.riwayat_transaksi_ll.tambah_akhir(transaksi)

        self._catat_aksi(
            tipe_aksi="PINJAM_BUKU",
            target_id=transaksi.id_transaksi,
            snapshot_data={
                "id_transaksi": transaksi.id_transaksi,
                "id_anggota": anggota.id_anggota,
                "id_buku": buku.id_buku,
            },
            keterangan=f"{anggota.id_anggota} meminjam {buku.id_buku}",
        )
        return transaksi

    def kembalikan_buku(self, id_transaksi, tanggal_kembali=None):
        kode_trx = str(id_transaksi).strip().upper()
        transaksi = self.daftar_transaksi.get(kode_trx)
        if transaksi is None:
            raise ValueError(f"Transaksi '{kode_trx}' tidak ditemukan.")

        tgl_kembali = tanggal_kembali or self.hari_acuan.isoformat()
        total_denda = transaksi.selesaikan_pengembalian(tgl_kembali)

        buku = self.daftar_buku.get(transaksi.id_buku)
        if buku is not None:
            buku.kembalikan_satu()

        anggota = self.daftar_anggota.get(transaksi.id_anggota)
        if anggota is not None:
            anggota.kurangi_pinjaman_aktif()

        self._catat_aksi(
            tipe_aksi="KEMBALIKAN_BUKU",
            target_id=transaksi.id_transaksi,
            snapshot_data={
                "id_transaksi": transaksi.id_transaksi,
                "id_anggota": transaksi.id_anggota,
                "id_buku": transaksi.id_buku,
                "tanggal_kembali": transaksi.tanggal_kembali.isoformat(),
                "total_denda": total_denda,
            },
            keterangan=f"Pengembalian {transaksi.id_transaksi} (Denda: Rp{total_denda})",
        )
        return transaksi

    def perpanjang_peminjaman(self, id_transaksi, tambahan_hari=3):
        kode_trx = str(id_transaksi).strip().upper()
        transaksi = self.daftar_transaksi.get(kode_trx)
        if transaksi is None:
            raise ValueError(f"Transaksi '{kode_trx}' tidak ditemukan.")

        batas_lama = transaksi.batas_kembali.isoformat()
        batas_baru = transaksi.perpanjang(tambahan_hari=tambahan_hari)

        self._catat_aksi(
            tipe_aksi="PERPANJANG_PINJAM",
            target_id=transaksi.id_transaksi,
            snapshot_data={
                "id_transaksi": transaksi.id_transaksi,
                "batas_lama": batas_lama,
                "tambahan_hari": int(tambahan_hari),
            },
            keterangan=f"Perpanjang {transaksi.id_transaksi} sampai {batas_baru.isoformat()}",
        )
        return transaksi

    def undo_aksi_terakhir(self):
        self._pastikan_admin_login()
        if self.stack_aksi.is_empty():
            raise ValueError("Tidak ada aksi di dalam stack untuk di-undo.")

        aksi = self.stack_aksi.pop()
        snap = aksi.snapshot_data or {}

        if aksi.tipe_aksi == "PINJAM_BUKU":
            trx = self.daftar_transaksi.get(snap.get("id_transaksi"))
            buku = self.daftar_buku.get(snap.get("id_buku"))
            anggota = self.daftar_anggota.get(snap.get("id_anggota"))
            if trx is not None:
                self.daftar_transaksi.delete(trx.id_transaksi)
                self.riwayat_transaksi_ll.hapus_berdasarkan(
                    lambda item: item.id_transaksi == trx.id_transaksi
                )
            if buku is not None and buku.stok_tersedia < buku.stok_total:
                buku.kembalikan_satu()
            if anggota is not None:
                anggota.kurangi_pinjaman_aktif()

        elif aksi.tipe_aksi == "KEMBALIKAN_BUKU":
            trx = self.daftar_transaksi.get(snap.get("id_transaksi"))
            buku = self.daftar_buku.get(snap.get("id_buku"))
            anggota = self.daftar_anggota.get(snap.get("id_anggota"))
            if trx is not None:
                trx.tanggal_kembali = None
                trx.status = "Dipinjam"
                trx.hari_terlambat = 0
                trx.total_denda = 0
            if buku is not None and buku.stok_tersedia > 0:
                buku.pinjam_satu()
            if anggota is not None:
                anggota.tambah_pinjaman_aktif()

        elif aksi.tipe_aksi == "PERPANJANG_PINJAM":
            trx = self.daftar_transaksi.get(snap.get("id_transaksi"))
            if trx is not None and snap.get("batas_lama"):
                from models.transaksi import _parse_tanggal

                trx.batas_kembali = _parse_tanggal(snap["batas_lama"])
                trx.jumlah_perpanjangan = max(0, trx.jumlah_perpanjangan - 1)

        elif aksi.tipe_aksi == "TAMBAH_BUKU":
            kode_buku = snap.get("id_buku")
            buku = self.daftar_buku.get(kode_buku)
            if buku is not None:
                self.daftar_buku.delete(kode_buku)
                self.katalog_array.hapus(buku)
                self.indeks_judul_bst.delete(buku.judul)

        elif aksi.tipe_aksi == "HAPUS_BUKU":
            if snap:
                buku_pulih = Buku(
                    id_buku=snap["id_buku"],
                    judul=snap["judul"],
                    penulis=snap["penulis"],
                    kategori=snap["kategori"],
                    tahun_terbit=snap["tahun_terbit"],
                    id_rak=snap["id_rak"],
                    stok_total=snap["stok_total"],
                    stok_tersedia=snap["stok_tersedia"],
                )
                self.daftar_buku.put(buku_pulih.id_buku, buku_pulih)
                self.katalog_array.append(buku_pulih)
                self.indeks_judul_bst.insert(buku_pulih.judul, buku_pulih)

        elif aksi.tipe_aksi == "TAMBAH_ANGGOTA":
            kode_anggota = snap.get("id_anggota")
            if kode_anggota and self.daftar_anggota.contains(kode_anggota):
                self.daftar_anggota.delete(kode_anggota)

        elif aksi.tipe_aksi == "TAMBAH_RAK":
            kode_rak = snap.get("id_rak")
            if kode_rak and self.daftar_rak.contains(kode_rak):
                self.daftar_rak.delete(kode_rak)
                self.peta_rak.hapus_node(kode_rak)

        return aksi

    def cari_buku_by_id(self, id_buku):
        return self.daftar_buku.get(str(id_buku).strip().upper())

    def cari_buku_by_judul_persis(self, judul):
        return self.indeks_judul_bst.search(judul)

    def cari_buku_by_awalan_judul(self, prefix):
        return self.indeks_judul_bst.cari_awalan(prefix)

    def cari_rute_rak(self, asal, tujuan):
        return self.peta_rak.jalur_terpendek(asal, tujuan)

    def daftar_transaksi_aktif(self):
        hasil = []
        for trx in self.riwayat_transaksi_ll:
            if trx.status == "Dipinjam":
                trx.hitung_denda(self.hari_acuan)
                hasil.append(trx)
        return hasil

    def daftar_transaksi_terlambat(self):
        hasil = []
        for trx in self.riwayat_transaksi_ll:
            if trx.status == "Dipinjam" and trx.cek_terlambat(self.hari_acuan):
                trx.hitung_denda(self.hari_acuan)
                hasil.append(trx)
        return hasil

    def total_denda_berjalan(self):
        total = 0
        for trx in self.riwayat_transaksi_ll:
            if trx.status == "Dikembalikan":
                total += trx.total_denda
            else:
                _, denda = trx.hitung_denda(self.hari_acuan)
                total += denda
        return total

    def ringkasan_sistem(self):
        return {
            "admin_aktif": self.admin_aktif.to_dict() if self.admin_aktif else None,
            "jumlah_rak": len(self.daftar_rak),
            "jumlah_buku": len(self.daftar_buku),
            "jumlah_anggota": len(self.daftar_anggota),
            "jumlah_transaksi": len(self.daftar_transaksi),
            "transaksi_aktif": len(self.daftar_transaksi_aktif()),
            "transaksi_terlambat": len(self.daftar_transaksi_terlambat()),
            "antrean_menunggu": len(self.antrean_pinjam),
            "riwayat_stack_aksi": len(self.stack_aksi),
            "total_denda": self.total_denda_berjalan(),
        }