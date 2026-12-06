# structures/bst.py
class NodeBST:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self._ukuran = 0

    def __len__(self):
        return self._ukuran

    def is_empty(self):
        return self.root is None

    def insert(self, key, value):
        kunci = str(key).strip().lower()
        if not kunci:
            raise ValueError("Key BST tidak boleh kosong.")

        def _sisip(node, k, val):
            if node is None:
                self._ukuran += 1
                return NodeBST(k, val)
            if k < node.key:
                node.left = _sisip(node.left, k, val)
            elif k > node.key:
                node.right = _sisip(node.right, k, val)
            else:
                node.value = val
            return node

        self.root = _sisip(self.root, kunci, value)

    def search(self, key):
        kunci = str(key).strip().lower()
        saat_ini = self.root
        while saat_ini is not None:
            if kunci == saat_ini.key:
                return saat_ini.value
            if kunci < saat_ini.key:
                saat_ini = saat_ini.left
            else:
                saat_ini = saat_ini.right
        return None

    def cari_awalan(self, prefix):
        awalan = str(prefix).strip().lower()
        hasil = []

        def _jelajah(node):
            if node is None:
                return
            _jelajah(node.left)
            if node.key.startswith(awalan):
                hasil.append(node.value)
            _jelajah(node.right)

        _jelajah(self.root)
        return hasil

    def _nilai_minimum(self, node):
        saat_ini = node
        while saat_ini.left is not None:
            saat_ini = saat_ini.left
        return saat_ini

    def delete(self, key):
        kunci = str(key).strip().lower()
        dihapus = [False]

        def _hapus(node, k):
            if node is None:
                return None
            if k < node.key:
                node.left = _hapus(node.left, k)
            elif k > node.key:
                node.right = _hapus(node.right, k)
            else:
                dihapus[0] = True
                self._ukuran -= 1
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                pengganti = self._nilai_minimum(node.right)
                node.key = pengganti.key
                node.value = pengganti.value
                node.right = _hapus_pengganti(node.right, pengganti.key)
            return node

        def _hapus_pengganti(node, k):
            if node is None:
                return None
            if k < node.key:
                node.left = _hapus_pengganti(node.left, k)
            elif k > node.key:
                node.right = _hapus_pengganti(node.right, k)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                pengganti = self._nilai_minimum(node.right)
                node.key = pengganti.key
                node.value = pengganti.value
                node.right = _hapus_pengganti(node.right, pengganti.key)
            return node

        self.root = _hapus(self.root, kunci)
        return dihapus[0]

    def inorder(self):
        hasil = []

        def _inorder(node):
            if node is None:
                return
            _inorder(node.left)
            hasil.append(node.value)
            _inorder(node.right)

        _inorder(self.root)
        return hasil

    def preorder(self):
        hasil = []

        def _preorder(node):
            if node is None:
                return
            hasil.append(node.value)
            _preorder(node.left)
            _preorder(node.right)

        _preorder(self.root)
        return hasil

    def postorder(self):
        hasil = []

        def _postorder(node):
            if node is None:
                return
            _postorder(node.left)
            _postorder(node.right)
            hasil.append(node.value)

        _postorder(self.root)
        return hasil

    def __iter__(self):
        return iter(self.inorder())

    def __str__(self):
        isi = ", ".join(f"{item}" for item in self.inorder())
        return f"BST(ukuran={self._ukuran}, inorder=[{isi}])"