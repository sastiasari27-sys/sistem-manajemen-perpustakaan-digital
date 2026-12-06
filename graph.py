# structures/graph.py
import heapq


class GraphLokasiRak:
    def __init__(self):
        self._adj = {}

    def tambah_node(self, node):
        simpul = str(node).strip().upper()
        if not simpul:
            raise ValueError("Nama node/lokasi tidak boleh kosong.")
        if simpul not in self._adj:
            self._adj[simpul] = []

    def tambah_edge(self, asal, tujuan, bobot=1, dua_arah=True):
        u = str(asal).strip().upper()
        v = str(tujuan).strip().upper()
        jarak = float(bobot)
        if not u or not v:
            raise ValueError("Node asal dan tujuan tidak boleh kosong.")
        if jarak < 0:
            raise ValueError("Bobot/jarak edge tidak boleh negatif.")

        self.tambah_node(u)
        self.tambah_node(v)

        self._set_tetangga(u, v, jarak)
        if dua_arah:
            self._set_tetangga(v, u, jarak)

    def _set_tetangga(self, sumber, tetangga, bobot):
        for i, (t, _) in enumerate(self._adj[sumber]):
            if t == tetangga:
                self._adj[sumber][i] = (tetangga, bobot)
                return
        self._adj[sumber].append((tetangga, bobot))

    def hapus_edge(self, asal, tujuan, dua_arah=True):
        u = str(asal).strip().upper()
        v = str(tujuan).strip().upper()
        if u in self._adj:
            self._adj[u] = [(t, b) for t, b in self._adj[u] if t != v]
        if dua_arah and v in self._adj:
            self._adj[v] = [(t, b) for t, b in self._adj[v] if t != u]

    def hapus_node(self, node):
        simpul = str(node).strip().upper()
        if simpul not in self._adj:
            return False
        del self._adj[simpul]
        for k in list(self._adj.keys()):
            self._adj[k] = [(t, b) for t, b in self._adj[k] if t != simpul]
        return True

    def ada_node(self, node):
        return str(node).strip().upper() in self._adj

    def tetangga(self, node):
        simpul = str(node).strip().upper()
        return list(self._adj.get(simpul, []))

    def semua_node(self):
        return list(self._adj.keys())

    def bfs(self, mulai):
        awal = str(mulai).strip().upper()
        if awal not in self._adj:
            return []
        terkunjungi = {awal}
        antrean = [awal]
        urutan = []

        while antrean:
            saat_ini = antrean.pop(0)
            urutan.append(saat_ini)
            for tetangga, _ in self._adj[saat_ini]:
                if tetangga not in terkunjungi:
                    terkunjungi.add(tetangga)
                    antrean.append(tetangga)
        return urutan

    def dfs(self, mulai):
        awal = str(mulai).strip().upper()
        if awal not in self._adj:
            return []
        terkunjungi = set()
        urutan = []

        def _telusuri(simpul):
            terkunjungi.add(simpul)
            urutan.append(simpul)
            for tetangga, _ in self._adj[simpul]:
                if tetangga not in terkunjungi:
                    _telusuri(tetangga)

        _telusuri(awal)
        return urutan

    def jalur_terpendek(self, asal, tujuan):
        u = str(asal).strip().upper()
        v = str(tujuan).strip().upper()
        if u not in self._adj or v not in self._adj:
            return None, float("inf")
        if u == v:
            return [u], 0.0

        jarak = {node: float("inf") for node in self._adj}
        sebelumnya = {node: None for node in self._adj}
        jarak[u] = 0.0
        pq = [(0.0, u)]

        while pq:
            jarak_saat_ini, simpul = heapq.heappop(pq)
            if jarak_saat_ini > jarak[simpul]:
                continue
            if simpul == v:
                break
            for tetangga, bobot in self._adj[simpul]:
                jarak_baru = jarak_saat_ini + bobot
                if jarak_baru < jarak[tetangga]:
                    jarak[tetangga] = jarak_baru
                    sebelumnya[tetangga] = simpul
                    heapq.heappush(pq, (jarak_baru, tetangga))

        if jarak[v] == float("inf"):
            return None, float("inf")

        jalur = []
        curr = v
        while curr is not None:
            jalur.append(curr)
            curr = sebelumnya[curr]
        jalur.reverse()
        return jalur, jarak[v]

    def to_dict(self):
        return {
            simpul: [{"tujuan": t, "bobot": b} for t, b in tetangga_list]
            for simpul, tetangga_list in self._adj.items()
        }

    def __len__(self):
        return len(self._adj)

    def __str__(self):
        ringkasan = ", ".join(
            f"{simpul}->[{', '.join(f'{t}({b})' for t, b in tet)}]"
            for simpul, tet in self._adj.items()
        )
        return f"GraphLokasiRak(jumlah_node={len(self._adj)}, {ringkasan})"