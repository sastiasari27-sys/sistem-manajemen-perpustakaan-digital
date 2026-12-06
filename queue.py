# structures/queue.py
class NodeQueue:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class QueueAntrean:
    def __init__(self):
        self.front = None
        self.rear = None
        self._ukuran = 0

    def __len__(self):
        return self._ukuran

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        node_baru = NodeQueue(data)
        if self.rear is None:
            self.front = node_baru
            self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru
        self._ukuran += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue kosong, tidak ada antrean untuk diproses.")
        data_keluar = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self._ukuran -= 1
        return data_keluar

    def peek(self):
        if self.is_empty():
            return None
        return self.front.data

    def cari(self, predikat):
        saat_ini = self.front
        while saat_ini is not None:
            if predikat(saat_ini.data):
                return saat_ini.data
            saat_ini = saat_ini.next
        return None

    def hapus_berdasarkan(self, predikat):
        sebelumnya = None
        saat_ini = self.front
        while saat_ini is not None:
            if predikat(saat_ini.data):
                if sebelumnya is None:
                    self.front = saat_ini.next
                else:
                    sebelumnya.next = saat_ini.next
                if saat_ini is self.rear:
                    self.rear = sebelumnya
                if self.front is None:
                    self.rear = None
                self._ukuran -= 1
                return saat_ini.data
            sebelumnya = saat_ini
            saat_ini = saat_ini.next
        return None

    def to_list(self):
        hasil = []
        saat_ini = self.front
        while saat_ini is not None:
            hasil.append(saat_ini.data)
            saat_ini = saat_ini.next
        return hasil

    def __iter__(self):
        saat_ini = self.front
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.next

    def __str__(self):
        isi = " <- ".join(str(item) for item in self)
        return f"QueueAntrean(ukuran={self._ukuran}, front->rear=[{isi}])"