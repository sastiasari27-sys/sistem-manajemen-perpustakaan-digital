# structures/dynamic_array.py
class DynamicArray:
    def __init__(self, kapasitas_awal=4):
        kapasitas = int(kapasitas_awal)
        if kapasitas < 1:
            raise ValueError("Kapasitas awal minimal 1.")
        self._kapasitas = kapasitas
        self._jumlah = 0
        self._data = [None] * self._kapasitas

    def _resize(self, kapasitas_baru):
        data_baru = [None] * kapasitas_baru
        for i in range(self._jumlah):
            data_baru[i] = self._data[i]
        self._data = data_baru
        self._kapasitas = kapasitas_baru

    def __len__(self):
        return self._jumlah

    def __getitem__(self, indeks):
        if indeks < 0:
            indeks += self._jumlah
        if indeks < 0 or indeks >= self._jumlah:
            raise IndexError("Indeks di luar jangkauan.")
        return self._data[indeks]

    def __setitem__(self, indeks, nilai):
        if indeks < 0:
            indeks += self._jumlah
        if indeks < 0 or indeks >= self._jumlah:
            raise IndexError("Indeks di luar jangkauan.")
        self._data[indeks] = nilai

    def is_empty(self):
        return self._jumlah == 0

    def kapasitas(self):
        return self._kapasitas

    def append(self, item):
        if self._jumlah == self._kapasitas:
            self._resize(self._kapasitas * 2)
        self._data[self._jumlah] = item
        self._jumlah += 1

    def insert(self, indeks, item):
        if indeks < 0:
            indeks += self._jumlah
        if indeks < 0 or indeks > self._jumlah:
            raise IndexError("Indeks sisip tidak valid.")
        if self._jumlah == self._kapasitas:
            self._resize(self._kapasitas * 2)
        for i in range(self._jumlah, indeks, -1):
            self._data[i] = self._data[i - 1]
        self._data[indeks] = item
        self._jumlah += 1

    def pop(self, indeks=None):
        if self._jumlah == 0:
            raise IndexError("Array kosong.")
        if indeks is None:
            indeks = self._jumlah - 1
        elif indeks < 0:
            indeks += self._jumlah
        if indeks < 0 or indeks >= self._jumlah:
            raise IndexError("Indeks di luar jangkauan.")

        nilai = self._data[indeks]
        for i in range(indeks, self._jumlah - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._jumlah - 1] = None
        self._jumlah -= 1

        if self._kapasitas > 4 and self._jumlah <= self._kapasitas // 4:
            self._resize(max(4, self._kapasitas // 2))
        return nilai

    def hapus(self, item):
        for i in range(self._jumlah):
            if self._data[i] == item:
                return self.pop(i)
        raise ValueError("Item tidak ditemukan di dalam array.")

    def cari(self, predikat):
        for i in range(self._jumlah):
            if predikat(self._data[i]):
                return self._data[i]
        return None

    def filter(self, predikat):
        hasil = DynamicArray()
        for i in range(self._jumlah):
            if predikat(self._data[i]):
                hasil.append(self._data[i])
        return hasil

    def to_list(self):
        return [self._data[i] for i in range(self._jumlah)]

    def __iter__(self):
        for i in range(self._jumlah):
            yield self._data[i]

    def __str__(self):
        isi = ", ".join(str(self._data[i]) for i in range(self._jumlah))
        return f"DynamicArray(jumlah={self._jumlah}, kapasitas={self._kapasitas}, isi=[{isi}])"