# structures/stack.py
class NodeStack:
    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class StackAksi:
    def __init__(self):
        self.top = None
        self._ukuran = 0

    def __len__(self):
        return self._ukuran

    def is_empty(self):
        return self.top is None

    def push(self, data):
        node_baru = NodeStack(data, self.top)
        self.top = node_baru
        self._ukuran += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack kosong, tidak ada aksi untuk di-pop.")
        data_keluar = self.top.data
        self.top = self.top.next
        self._ukuran -= 1
        return data_keluar

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def clear(self):
        self.top = None
        self._ukuran = 0

    def to_list(self):
        hasil = []
        saat_ini = self.top
        while saat_ini is not None:
            hasil.append(saat_ini.data)
            saat_ini = saat_ini.next
        return hasil

    def __iter__(self):
        saat_ini = self.top
        while saat_ini is not None:
            yield saat_ini.data
            saat_ini = saat_ini.next

    def __str__(self):
        isi = " | ".join(str(item) for item in self)
        return f"StackAksi(ukuran={self._ukuran}, top->bottom=[{isi}])"