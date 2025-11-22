import os

class Node:
    def __init__(self, kode_barang, nama_barang, stok, harga):
        self.kode_barang = kode_barang
        self.nama_barang = nama_barang
        self.stok = stok
        self.harga = harga
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, kode_barang, nama_barang, stok, harga):
        if not self.root:
            self.root = Node(kode_barang, nama_barang, stok, harga)
        else:
            self._insert(self.root, kode_barang, nama_barang, stok, harga)

    def _insert(self, current, kode_barang, nama, stok, harga):
        if kode_barang < current.kode_barang:
            if current.left:
                self._insert(current.left, kode_barang, nama, stok, harga)
            else:
                current.left = Node(kode_barang, nama, stok, harga)
        elif kode_barang > current.kode_barang:
            if current.right:
                self._insert(current.right, kode_barang, nama, stok, harga)
            else:
                current.right = Node(kode_barang, nama, stok, harga)
        else:
            print("SKU sudah terdaftar. Data tidak disimpan.")

    def search(self, kode_barang):
        return self._search(self.root, kode_barang)

    def _search(self, current, kode_barang):
        if not current:
            return None
        if current.kode_barang == kode_barang:
            return current
        elif kode_barang < current.kode_barang:
            return self._search(current.left, kode_barang)
        else:
            return self._search(current.right, kode_barang)

    def inorder_traversal(self, node):
        if node:
            self.inorder_traversal(node.left)
            print(f"Kode: {node.kode_barang}, Nama: {node.nama_barang}, Stok: {node.stok}, Harga: {node.harga}")
            self.inorder_traversal(node.right)

bst = BST()
transaksi = []
suppliers = []
suppliers_dict = {}

def menu_utama():
    while True:
        os.system('cls')
        print('====== WELCOME =====')
        print("\n[1] Kelola stok barang")
        print("[2] Kelola transaksi konsumen")
        print("[3] kelola supplier")
        print("[0] Exit program")
        pilihan = input("Masukkan pilihan: ")

        if pilihan == '1':
            menu_stok()
        elif pilihan == '2':
            menu_transaksi()
        elif pilihan == '3':
            kelola_supplier()
        elif pilihan == '0':
            print("Terima kasih. Program selesai.")
            exit()
        else:
            print("Masukkan pilihan yang tersedia.")

def menu_stok():
    while True:
        print("\n[1.1] Input data stok barang")
        print("[1.2] Restok barang")
        print("[0] Kembali ke menu utama")
        pilihan = input("Masukkan pilihan: ")

        if pilihan == '1':
            kode = input("Masukkan kode barang (4 digit): ")
            if len(kode) != 4 or not kode.isdigit():
                print("Kode harus 4 digit angka.")
                continue
            elif bst.search(kode):
                print("SKU sudah terdaftar. Input ditolak.")
                continue
            nama = input("Masukkan nama barang: ")
            try:
                harga = int(input("Masukkan harga satuan: "))
                stok = int(input("Masukkan jumlah stok: "))
            except ValueError:
                print("Input harus berupa angka.")
                continue
            bst.insert(kode, nama, stok, harga)
            print("Barang berhasil ditambahkan.")
        elif pilihan == '2':
            kode = input("Masukkan kode barang yang akan direstok: ")
            node = bst.search(kode)
            if node:
                try:
                    tambahan = int(input("Masukkan tambahan stok: "))
                except ValueError:
                    print("Input tidak valid.")
                    continue
                node.stok += tambahan
                print("Stok berhasil diperbarui.")
            else:
                print("SKU tidak ditemukan. Lakukan input data stok terlebih dahulu.")
        elif pilihan == '0':
            break
        else:
            print("Masukkan pilihan yang benar.")

def menu_transaksi():
    while True:
        print("\n[2.1] Input data transaksi baru")
        print("[2.2] Lihat data seluruh transaksi konsumen")
        print("[2.3] Lihat data transaksi berdasarkan subtotal")
        print("[0] Kembali ke menu utama")
        pilihan = input("Masukkan pilihan: ")

        if pilihan == '1':
            nama_konsumen = input("Masukkan nama konsumen: ")
            while True:
                sku = input("Masukkan SKU barang yang dibeli: ")
                node = bst.search(sku)
                if not node:
                    print("No. SKU belum terdaftar.")
                    lanjut = input("Lanjutkan transaksi? (Y/N): ").lower()
                    if lanjut != 'y':
                        break
                    continue
                print(f"{node.nama_barang}, Harga: {node.harga}, Stok: {node.stok}")
                try:
                    jumlah_beli = int(input("Masukkan jumlah pembelian: "))
                except ValueError:
                    print("Input harus berupa angka.")
                    continue
                if jumlah_beli > node.stok:
                    print("Jumlah stok tidak mencukupi.")
                    lanjut = input("Ingin lanjut transaksi? (Y/N): ").lower()
                    if lanjut != 'y':
                        break
                    continue
                node.stok -= jumlah_beli
                subtotal = jumlah_beli * node.harga
                transaksi.append({
                    'konsumen': nama_konsumen,
                    'sku': sku,
                    'nama': node.nama_barang,
                    'jumlah': jumlah_beli,
                    'subtotal': subtotal
                })
                print("Data transaksi konsumen berhasil diinputkan.")
                lagi = input("Tambahkan pembelian untuk konsumen ini? (Y/N): ").lower()
                if lagi != 'y':
                    break

        elif pilihan == '2':
            if not transaksi:
                print("Belum ada transaksi.")
            else:
                print("\nDaftar Seluruh Transaksi:")
                for t in transaksi:
                    print(f"Konsumen: {t['konsumen']}, SKU: {t['sku']}, Nama: {t['nama']}, Jumlah: {t['jumlah']}, Subtotal: {t['subtotal']}")

        elif pilihan == '3':
            if not transaksi:
                print("Belum ada transaksi.")
            else:
                sorted_transaksi = sorted(transaksi, key=lambda x: x['subtotal'], reverse=True)
                print("\nTransaksi Berdasarkan Subtotal (Terbesar ke Terkecil):")
                for t in sorted_transaksi:
                    print(f"Konsumen: {t['konsumen']}, SKU: {t['sku']}, Nama: {t['nama']}, Jumlah: {t['jumlah']}, Subtotal: {t['subtotal']}")
        elif pilihan == '0':
           break
        else:
            print("Masukkan pilihan yang benar.")

def kelola_supplier():
    while True:
        print("\n--- MENU KELOLA SUPPLIER ---")
        print("[3.1] Input Data Supplier")
        print("[3.2] Daftar Barang-Supplier")
        print("[3.3] Tampil Barang-Supplier")
        print("[0] Kembali ke menu utama")
        pilihan = input("Masukkan pilihan: ")
        
        if pilihan == '1':
            while True:
                id_supplier = input("Masukkan No. ID Supplier: ")
                nama_perusahaan = input("Masukkan Nama Perusahaan Supplier: ")
                alamat = input("Masukkan Alamat Perusahaan Supplier: ")
                contact = input("Masukkan Nama Contact Person: ")
                telp = input("Masukkan No. Telp Contact Person: ")
                suppliers.append({
                    'id': id_supplier,
                    'perusahaan': nama_perusahaan,
                    'alamat': alamat,
                    'contact': contact,
                    'telp': telp
                    })
                print("Data Supplier Berhasil Diinputkan.")
                lagi = input("Apakah ingin menambahkan data supplier lagi (Y/N)?: ").lower()
                if lagi != 'y':
                    break
        elif pilihan == '2':
            if not suppliers:
                print("Belum terdapat data supplier. Silakan input data supplier terlebih dahulu.")
                input("Tekan Enter untuk kembali...")
                return
            print("Data Supplier:")
            for s in suppliers:
                print(f"ID: {s['id']}, Nama Perusahaan: {s['perusahaan']}")
            id_supplier = input("Masukkan No. ID Supplier yang akan dipilih: ")# Verifikasi keberadaan supplier
            found = False
            for s in suppliers:
                if s['id'] == id_supplier:
                    found = True
                    break
            if not found:
                print("Supplier tidak ditemukan.")
                input("Tekan Enter untuk kembali...")
                return
            items = []
            def collect_items(node):
                if node:
                    collect_items(node.left)
                    items.append({
                        'sku': node.kode_barang,
                        'nama': node.nama_barang,
                        'stok': node.stok,
                        'harga': node.harga
                        })
                    collect_items(node.right)
            collect_items(bst.root)
            if not items:
                print("Belum terdapat data stok barang di sistem.")
                input("Tekan Enter untuk kembali...")
                return
            print("Data Barang:")
            for item in items:
                print(f"SKU: {item['sku']}, Nama: {item['nama']}, Stok: {item['stok']}, Harga: {item['harga']}")
                # Proses pendaftaran barang ke supplier
            while True:
                sku = input("Masukkan SKU barang yang dipilih (atau ketik 'selesai' untuk selesai): ")
                if sku.lower() == 'selesai':
                    break
                barang_node = bst.search(sku)
                if not barang_node:
                    print("SKU tidak ditemukan dalam sistem.")
                    continue
                already_assigned = False  # Periksa apakah SKU sudah didaftarkan pada supplier lain
                for sup_id, sku_list in suppliers_dict.items():
                    if sku in sku_list:
                        print("Barang sudah disuplai oleh supplier lain. Proses dibatalkan untuk SKU ini.")
                        already_assigned = True
                        break
                    if already_assigned:
                        continue
                    if id_supplier in suppliers_dict:  # Daftarkan SKU untuk supplier yang dipilih
                        if sku in suppliers_dict[id_supplier]:
                            print("Barang sudah didaftarkan untuk supplier ini.")
                            continue
                        else:
                            suppliers_dict[id_supplier].append(sku)
                    else:
                        suppliers_dict[id_supplier] = [sku]
                    print("Barang berhasil didaftarkan untuk supplier tersebut.")
                    lagi = input("Ingin mendaftarkan SKU lainnya? (Y/N): ").lower()
                    if lagi != 'y':
                        break
        elif pilihan == '3':
            if not suppliers:
                print("Tidak ada supplier yang terdaftar.")
                input("Tekan Enter untuk kembali...")
                return
            for s in suppliers:
                print(f"ID Supplier: {s['id']}")
                print(f"Nama Perusahaan: {s['perusahaan']}")
                print(f"Alamat: {s['alamat']}")
                print(f"Contact Person: {s['contact']}, Telp: {s['telp']}")
                if s['id'] in suppliers_dict:
                    sku_list = suppliers_dict[s['id']]
                    total_barang = len(sku_list)
                    komisi = total_barang * 10000  
                    print(f"Status Supplier: Aktif")
                    print(f"Komisi Supplier: {komisi}")
                    print("Barang yang disuplai:")
                    for sku in sku_list:
                        barang = bst.search(sku)
                        if barang:
                            print(f"  SKU: {barang.kode_barang}, Nama: {barang.nama_barang}, Harga: {barang.harga}")
                        else:
                            print("Belum ada barang yang disuplai oleh supplier ini.")
                            print("-------------------------------")
                            input("Tekan Enter untuk kembali...")
        elif pilihan == '0':
            break
        else:
            print("Masukkan pilihan yang benar.")
            input("Tekan Enter untuk melanjutkan...")
            
menu_utama()

