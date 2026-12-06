# structures/linked_list.py
class NodeLL:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._ukuran = 0

    def __len__(self):
        return self._ukuran

    def is_empty(self):
        return self._ukuran == 0

    def tambah_awal(self, data):
        node_baru = NodeLL(data, self.head)
        self.head = node_baru
        if self.tail is None:
            self.tail = node_baru
        self._ukuran += 1

    def tambah_akhir(self, data):
        node_baru = NodeLL(data)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
        self._ukuran += 1

    def hapus_awal(self):
        if self.head is None:
            raise IndexError("LinkedList kosong.")
        data_dihapus = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._ukuran -= 1
        return data_dihapus

    def hapus_berdasarkan(self, predikat):
        sebelumnya = None
        saat_ini = self.head
        while saat_ini is not None:
            if predikat(saat_ini.data):
                if sebelumnya is None:
                    self.head = saat_ini.next
                else:
                    sebelumnya.next = saat_ini.next
                if saat_ini is self.tail:
                    self.tail = sebelumnya
                self._ukuran -= 1
                return saat_ini.data
            sebelumnya = saat_ini
            saat_ini = saat_ini.next
        return None

    def cari(self, predikat):
        saat_ini = self.head
        while saat_ini is not None:
            if predikat(saat_ini.data):
                return saat_ini.data
            saat_ini = saat_ini.next
        return None

    def to_list(self):
        hasil = []
        saat_ini = self.head
        while saat_ini is not None:
            hasil.append(saat_ini.data)
            saat_ini = saat_ini.next
        return hasil

    def __iter__(self):
        saat_ini = self.head
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.next

    def __str__(self):
        isi = " -> ".join(str(item) for item in self)
        return f"LinkedList(ukuran={self._ukuran}, isi=[{isi}])"