# structures/hash_table.py
class _EntryHash:
    def __init__(self, key, value):
        self.key = key
        self.value = value


class HashTable:
    def __init__(self, kapasitas_awal=16, batas_load_factor=0.75):
        kapasitas = int(kapasitas_awal)
        if kapasitas < 4:
            raise ValueError("Kapasitas awal HashTable minimal 4.")
        self._kapasitas = kapasitas
        self._batas_load_factor = float(batas_load_factor)
        self._ukuran = 0
        self._buckets = [[] for _ in range(self._kapasitas)]

    def _normalisasi_kunci(self, key):
        kunci = str(key).strip().upper()
        if not kunci:
            raise ValueError("Key HashTable tidak boleh kosong.")
        return kunci

    def _hash(self, kunci):
        total = 0
        for i, karakter in enumerate(kunci):
            total = (total * 31 + ord(karakter) * (i + 1)) % (10**9 + 7)
        return total % self._kapasitas

    def _load_factor(self):
        return self._ukuran / self._kapasitas

    def _rehash(self, kapasitas_baru):
        bucket_lama = self._buckets
        self._kapasitas = kapasitas_baru
        self._ukuran = 0
        self._buckets = [[] for _ in range(self._kapasitas)]

        for bucket in bucket_lama:
            for entry in bucket:
                self.put(entry.key, entry.value)

    def __len__(self):
        return self._ukuran

    def is_empty(self):
        return self._ukuran == 0

    def kapasitas(self):
        return self._kapasitas

    def put(self, key, value):
        kunci = self._normalisasi_kunci(key)
        indeks = self._hash(kunci)
        bucket = self._buckets[indeks]

        for entry in bucket:
            if entry.key == kunci:
                entry.value = value
                return

        bucket.append(_EntryHash(kunci, value))
        self._ukuran += 1

        if self._load_factor() > self._batas_load_factor:
            self._rehash(self._kapasitas * 2)

    def get(self, key, default=None):
        kunci = self._normalisasi_kunci(key)
        indeks = self._hash(kunci)
        for entry in self._buckets[indeks]:
            if entry.key == kunci:
                return entry.value
        return default

    def contains(self, key):
        kunci = self._normalisasi_kunci(key)
        indeks = self._hash(kunci)
        for entry in self._buckets[indeks]:
            if entry.key == kunci:
                return True
        return False

    def delete(self, key):
        kunci = self._normalisasi_kunci(key)
        indeks = self._hash(kunci)
        bucket = self._buckets[indeks]

        for i, entry in enumerate(bucket):
            if entry.key == kunci:
                nilai = entry.value
                bucket.pop(i)
                self._ukuran -= 1
                return nilai
        return None

    def keys(self):
        hasil = []
        for bucket in self._buckets:
            for entry in bucket:
                hasil.append(entry.key)
        return hasil

    def values(self):
        hasil = []
        for bucket in self._buckets:
            for entry in bucket:
                hasil.append(entry.value)
        return hasil

    def items(self):
        hasil = []
        for bucket in self._buckets:
            for entry in bucket:
                hasil.append((entry.key, entry.value))
        return hasil

    def clear(self):
        self._ukuran = 0
        self._buckets = [[] for _ in range(self._kapasitas)]

    def __iter__(self):
        for bucket in self._buckets:
            for entry in bucket:
                yield entry.value

    def __str__(self):
        pasangan = ", ".join(f"{k}: {v}" for k, v in self.items())
        return f"HashTable(ukuran={self._ukuran}, kapasitas={self._kapasitas}, isi={{{pasangan}}})"