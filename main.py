# main.py
import time
from datetime import date
from perpustakaan import Perpustakaan


def _header(judul):
    print(f"\n{judul}")


def _list(items, kosong="Tidak ada data."):
    if not items:
        print(f"- {kosong}")
        return
    for i, item in enumerate(items, 1):
        print(f"{i}. {item}")


def _teks(label):
    while True:
        val = input(label).strip()
        if val:
            return val
        print("Input tidak boleh kosong.")


def _angka(label, min_val=None):
    while True:
        try:
            n = int(input(label).strip())
            if min_val is not None and n < min_val:
                print(f"Minimal {min_val}.")
                continue
            return n
        except ValueError:
            print("Masukkan angka bulat valid.")


def _cek_admin(app):
    if app.admin_aktif is not None:
        return True
    if input("Belum login admin. Login sekarang? (y/n): ").strip().lower() != "y":
        return False
    try:
        adm = app.login_admin(_teks("ID Admin (contoh ADMHAN): "))
        print(f"Login berhasil: {adm}")
        return True
    except ValueError as err:
        print(f"Gagal login: {err}")
        return False


def _cetak_tree(node, prefix="", kiri=True, level=1, maks_level=None):
    if node is None:
        return
    if maks_level is not None and level > maks_level:
        return
    if node.right is not None and (maks_level is None or level < maks_level):
        _cetak_tree(node.right, prefix + ("│   " if kiri else "    "), False, level + 1, maks_level)
    print(f"{prefix}{'└── ' if kiri else '┌── '}(L{level}) [{node.key}] {node.value}")
    if node.left is not None and (maks_level is None or level < maks_level):
        _cetak_tree(node.left, prefix + ("    " if kiri else "│   "), True, level + 1, maks_level)


def _jalankan_benchmark(app, n_uji):
    t0 = time.perf_counter()
    for i in range(n_uji):
        app.daftar_buku.get(f"BK-{(i % 10) + 1:03d}")
    w_hash = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    for i in range(n_uji):
        app.indeks_judul_bst.search("Struktur Data dan Algoritma" if i % 2 == 0 else "Pengantar Basis Data")
    w_bst = (time.perf_counter() - t0) * 1000

    t0 = time.perf_counter()
    for _ in range(n_uji):
        app.peta_rak.jalur_terpendek("PINTU_MASUK", "RAK-C1")
    w_graph = (time.perf_counter() - t0) * 1000

    print(f"\n[Benchmark {n_uji} record]")
    print(f"  - HashTable.get()         : {w_hash:.4f} ms")
    print(f"  - BST.search()            : {w_bst:.4f} ms")
    print(f"  - Graph.jalur_terpendek() : {w_graph:.4f} ms")


def _jumlah_pinjaman_aktif(agt):
    nilai = getattr(agt, "jumlah_pinjaman_aktif", None)
    if nilai is None:
        nilai = getattr(agt, "pinjaman_aktif", 0)
    if isinstance(nilai, (list, tuple, set, dict)):
        return len(nilai)
    return int(nilai or 0)


def menu_buku(app):
    while True:
        _header("MANAJEMEN BUKU (LIST + BST)")
        print("1. Tambah Buku")
        print("2. Hapus Buku")
        print("3. Tampilkan Buku (Inorder, Preorder, Postorder)")
        print("4. Tampilkan Bentuk Tree BST")
        print("5. Tampilkan Semua Buku")
        print("0. Keluar")

        p = input("Pilih menu: ").strip()
        if p == "1" and _cek_admin(app):
            try:
                b = app.tambah_buku(
                    _teks("ID Buku (contoh BK-011): "),
                    _teks("Judul Buku: "),
                    _teks("Penulis: "),
                    _teks("Kategori: "),
                    _angka("Tahun Terbit: ", 1000),
                    _teks("ID Rak (contoh RAK-A1): "),
                    _angka("Stok Total: ", 1),
                )
                print(f"Berhasil ditambah: {b}")
            except (PermissionError, ValueError) as err:
                print(f"Gagal: {err}")
        elif p == "2" and _cek_admin(app):
            try:
                b = app.hapus_buku(_teks("ID Buku yang dihapus: "))
                print(f"Berhasil dihapus: {b}")
            except (PermissionError, ValueError) as err:
                print(f"Gagal: {err}")
        elif p == "3":
            sub = input("Pilih (a=Inorder, b=Preorder, c=Postorder, d=Semua): ").strip().lower()
            if sub not in ("a", "b", "c", "d"):
                print("Pilihan traversal tidak valid.")
                continue
            while True:
                raw_max = input("Masukkan jumlah data tampil (min 1, max 100, kosong = semua): ").strip()
                if not raw_max:
                    maks = None
                    break
                if raw_max.isdigit() and 1 <= int(raw_max) <= 100:
                    maks = int(raw_max)
                    break
                print("Input tidak valid! Masukkan angka antara 1 sampai 100.")

            if sub in ("a", "d"):
                print("\n-- Inorder --")
                data = app.indeks_judul_bst.inorder()
                _list(data[:maks] if maks else data)
            if sub in ("b", "d"):
                print("\n-- Preorder --")
                data = app.indeks_judul_bst.preorder()
                _list(data[:maks] if maks else data)
            if sub in ("c", "d"):
                print("\n-- Postorder --")
                data = app.indeks_judul_bst.postorder()
                _list(data[:maks] if maks else data)
        elif p == "4":
            if app.indeks_judul_bst.is_empty():
                print("- Tree BST kosong.")
            else:
                raw_lvl = input("Batasi sampai level berapa? (contoh 3, kosongkan = semua): ").strip()
                maks_lvl = int(raw_lvl) if raw_lvl.isdigit() and int(raw_lvl) >= 1 else None
                _cetak_tree(app.indeks_judul_bst.root, maks_level=maks_lvl)
        elif p == "5":
            _list(app.katalog_array.to_list(), "Daftar buku kosong.")
        elif p == "0":
            break
        elif p in ("1", "2"):
            pass
        else:
            print("Pilihan tidak valid.")


def menu_anggota(app):
    while True:
        _header("MANAJEMEN ANGGOTA (HASH TABLE)")
        print("1. Daftar Anggota Baru")
        print("2. Cari Anggota")
        print("3. Hapus Anggota")
        print("4. Tampilkan Daftar Anggota")
        print("0. Kembali")

        p = input("Pilih menu: ").strip()
        if p == "1" and _cek_admin(app):
            try:
                agt = app.tambah_anggota(
                    _teks("ID Anggota (contoh MHS-004): "),
                    _teks("Nama Anggota: "),
                    _teks("Kontak: "),
                )
                print(f"Berhasil didaftarkan: {agt}")
            except (PermissionError, ValueError) as err:
                print(f"Gagal: {err}")
        elif p == "2":
            agt = app.daftar_anggota.get(_teks("ID Anggota: ").upper())
            print(agt if agt else "Anggota tidak ditemukan.")
        elif p == "3" and _cek_admin(app):
            kode = _teks("ID Anggota yang dihapus: ").upper()
            agt = app.daftar_anggota.get(kode)
            if agt is None:
                print("Anggota tidak ditemukan.")
            else:
                jml_aktif = _jumlah_pinjaman_aktif(agt)
                if jml_aktif > 0:
                    print(f"Gagal: masih ada {jml_aktif} pinjaman aktif.")
                else:
                    print(f"Berhasil dihapus: {app.daftar_anggota.delete(kode)}")
        elif p == "4":
            _list(app.daftar_anggota.values(), "Belum ada anggota.")
        elif p == "0":
            break
        elif p in ("1", "3"):
            pass
        else:
            print("Pilihan tidak valid.")


def menu_pinjam_kembali(app):
    while True:
        _header("PEMINJAMAN & PENGEMBALIAN BUKU")
        print("1. Pinjam Buku")
        print("2. Kembalikan Buku")
        print("3. Perpanjang Peminjaman")
        print("4. Lihat Peminjaman Aktif Anggota")
        print("0. Keluar")

        p = input("Pilih menu: ").strip()
        if p == "1":
            try:
                trx = app.pinjam_buku(_teks("ID Anggota: "), _teks("ID Buku: "))
                print(f"Pinjam berhasil: {trx}")
            except ValueError as err:
                print(f"Info/Gagal: {err}")
        elif p == "2":
            try:
                trx = app.kembalikan_buku(_teks("ID Transaksi: "))
                print(f"Pengembalian selesai: {trx}")
            except ValueError as err:
                print(f"Gagal: {err}")
        elif p == "3":
            try:
                trx = app.perpanjang_peminjaman(_teks("ID Transaksi: "), _angka("Tambahan hari: ", 1))
                print(f"Perpanjangan berhasil: {trx}")
            except ValueError as err:
                print(f"Gagal: {err}")
        elif p == "4":
            kode = _teks("ID Anggota: ").upper()
            aktif = [t for t in app.daftar_transaksi_aktif() if t.id_anggota == kode]
            _list(aktif, f"Tidak ada peminjaman aktif untuk {kode}.")
        elif p == "0":
            break
        else:
            print("Pilihan tidak valid.")


def menu_antrean(app):
    while True:
        _header("ANTREAN PEMINJAMAN (QUEUE)")
        print("1. Tambah anggota ke antrean buku (enqueue)")
        print("2. Layani antrean terdepan (dequeue)")
        print("3. Lihat antrean terdepan (front/peek)")
        print("4. Tampilkan seluruh antrean")
        print("0. Kembali")

        p = input("Pilih menu: ").strip()
        if p == "1":
            try:
                ant = app.daftar_antrean_pinjam(_teks("ID Anggota: "), _teks("ID Buku: "))
                print(f"Masuk antrean: {ant}")
            except ValueError as err:
                print(f"Gagal: {err}")
        elif p == "2" and _cek_admin(app):
            try:
                print(f"Dilayani menjadi transaksi: {app.proses_antrean_berikutnya()}")
            except (PermissionError, ValueError) as err:
                print(f"Gagal: {err}")
        elif p == "3":
            print(app.antrean_pinjam.peek() or "Antrean kosong.")
        elif p == "4":
            _list(app.antrean_pinjam.to_list(), "Seluruh antrean kosong.")
        elif p == "0":
            break
        elif p == "2":
            pass
        else:
            print("Pilihan tidak valid.")


def menu_riwayat_undo(app):
    while True:
        _header("RIWAYAT & UNDO REDO (LINKED LIST + STACK)")
        print("1. Tampilkan riwayat transaksi (linked list)")
        print("2. Cari riwayat berdasarkan ID Anggota")
        print("3. Lihat aksi terakhir (stack peek)")
        print("4. Tampilkan seluruh stack aksi")
        print("5. Batalkan aksi terakhir (undo / pop)")
        print("0. Kembali")

        p = input("Pilih menu: ").strip()
        if p == "1":
            _list(app.riwayat_transaksi_ll.to_list(), "Riwayat kosong.")
        elif p == "2":
            kode = _teks("ID Anggota: ").upper()
            _list([t for t in app.riwayat_transaksi_ll if t.id_anggota == kode], f"Tidak ada riwayat {kode}.")
        elif p == "3":
            print(app.stack_aksi.peek() or "Stack aksi kosong.")
        elif p == "4":
            _list(app.stack_aksi.to_list(), "Stack aksi kosong.")
        elif p == "5" and _cek_admin(app):
            try:
                print(f"Berhasil undo: {app.undo_aksi_terakhir()}")
            except (PermissionError, ValueError) as err:
                print(f"Gagal undo: {err}")
        elif p == "0":
            break
        elif p == "5":
            pass
        else:
            print("Pilihan tidak valid.")


def menu_rak(app):
    while True:
        _header("LOKASI RAK (GRAPH, BFS/DFS)")
        print("1. Tampilkan adjacency list graph rak")
        print("2. BFS dari simpul awal")
        print("3. DFS dari simpul awal")
        print("4. Penjelasan jenis graph utama")
        print("5. Ilustrasi variasi graph (berarah/tidak, berbobot/tidak)")
        print("6. Cari lokasi rak sebuah buku")
        print("0. Kembali")

        p = input("Pilih menu: ").strip()
        if p == "1":
            for s in app.peta_rak.semua_node():
                tet = ", ".join(f"{t}({b})" for t, b in app.peta_rak.tetangga(s))
                print(f"- {s} -> [{tet}]")
        elif p == "2":
            urut = app.peta_rak.bfs(_teks("Simpul awal BFS: "))
            print("BFS:", " -> ".join(urut) if urut else "Simpul tidak ditemukan.")
        elif p == "3":
            urut = app.peta_rak.dfs(_teks("Simpul awal DFS: "))
            print("DFS:", " -> ".join(urut) if urut else "Simpul tidak ditemukan.")
        elif p == "4":
            print("- Undirected: sisi tanpa arah (bolak-balik).\n- Directed: sisi punya arah asal -> tujuan.")
            print("- Weighted: sisi punya bobot (jarak/waktu).\n- Unweighted: sisi tanpa bobot khusus.")
        elif p == "5":
            print("- Tidak berarah & berbobot: PINTU_MASUK --(5)-- RAK-A1\n- Berarah & berbobot: PINTU_MASUK --(5)--> RAK-A1")
            print("- Berarah & tidak berbobot: RAK-A1 --> RAK-A2\n- Tidak berarah & tidak berbobot: RAK-A1 --- RAK-B1")
        elif p == "6":
            kunci = _teks("ID atau Judul Buku: ")
            cocok = app.cari_buku_by_awalan_judul(kunci)
            buku = (
                app.cari_buku_by_id(kunci.upper())
                or app.cari_buku_by_id(kunci)
                or app.cari_buku_by_judul_persis(kunci)
                or (cocok[0] if cocok else None)
            )
            if not buku:
                print("Buku tidak ditemukan.")
            else:
                jalur, jarak = app.cari_rute_rak("PINTU_MASUK", buku.id_rak)
                print(f"Buku: {buku.judul} | Rak: {app.daftar_rak.get(buku.id_rak) or buku.id_rak}")
                if jalur:
                    print(f"Rute: {' -> '.join(jalur)} (Bobot: {jarak})")
                else:
                    print("Rute ke rak tidak ditemukan.")
        elif p == "0":
            break
        else:
            print("Pilihan tidak valid.")


def menu_kompleksitas(app):
    while True:
        _header("ANALISIS KOMPLEKSITAS & BENCHMARK")
        print("1. Tampilkan tabel analisis Big-O")
        print("2. Jalankan benchmark (100, 1.000, 10.000 record)")
        print("3. Jalankan benchmark ukuran custom")
        print("0. Kembali")

        p = input("Pilih menu: ").strip()
        if p == "1":
            print("Cari Buku ID (Hash): O(1) rata-rata | Cari Judul (BST): O(log n) | Traversal: O(n)")
            print("Queue/Stack: O(1) | BFS/DFS: O(V + E) | Jalur Terpendek: O((V + E) log V)")
        elif p == "2":
            for n in (100, 1000, 10000):
                _jalankan_benchmark(app, n)
        elif p == "3":
            _jalankan_benchmark(app, _angka("Jumlah record custom: ", 1))
        elif p == "0":
            break
        else:
            print("Pilihan tidak valid.")


def menu_simulasi():
    _header("MUAT DATA SIMULASI")
    app_baru = Perpustakaan(hari_acuan=date.today())
    for k, v in app_baru.ringkasan_sistem().items():
        print(f"- {k}: {v}")
    input("\nTekan Enter untuk kembali...")
    return app_baru


def jalankan():
    app = Perpustakaan(hari_acuan=date.today())
    while True:
        print("\nPERPUSTAKAAN DIGITAL - UNIVERSITAS")
        print("1. Manajemen Buku")
        print("2. Manajemen Anggota")
        print("3. Peminjaman & Pengembalian")
        print("4. Antrean Peminjaman")
        print("5. Riwayat & Undo")
        print("6. Lokasi Rak")
        print("7. Analisis Kompleksitas & Benchmark")
        print("8. Muat Data Simulasi")
        print("0. Keluar")

        p = input("Pilih menu: ").strip()
        if p == "1":
            menu_buku(app)
        elif p == "2":
            menu_anggota(app)
        elif p == "3":
            menu_pinjam_kembali(app)
        elif p == "4":
            menu_antrean(app)
        elif p == "5":
            menu_riwayat_undo(app)
        elif p == "6":
            menu_rak(app)
        elif p == "7":
            menu_kompleksitas(app)
        elif p == "8":
            app = menu_simulasi()
        elif p == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    jalankan()