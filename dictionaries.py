# PYTHON DICTIONARY (dict)
# 1. Konsep Inti (yang WAJIB nempel di kepala)

# Dictionary itu tempat nyimpen data dalam bentuk key : value.
# Pola pikirnya gini:
    # Key = label / nama data
    # Value = isi datanya

# Cocok buat data yang punya identitas jelas.
# Contoh: brand mobil, nama orang, setting aplikasi, config sistem.

# Ciri utama dictionary:
    # Ordered (Python ≥ 3.7) → urutan disimpan
    # Changeable → bisa diubah, ditambah, dihapus
    # No duplicate key → key kembar = ditimpa, bukan error
    # Akses pakai key, bukan index  

# 2. Contoh Dictionary Dasar
# Membuat dictionary sederhana
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

# Mencetak seluruh isi dictionary
print(thisdict)


# 📌 Catatan 
# Kurung kurawal {} + key: value = dictionary.

# 3. Akses Data Dictionary
# Dictionary TIDAK PAKAI INDEX, tapi pakai KEY.

# Mengambil value berdasarkan key
print(thisdict["brand"])  # Output: Ford


# Kalau lu mikir:
    # “brand itu index ke-0 ya?”
    # Salah. Itu kebiasaan list.
    # Dictionary itu label-based, bukan posisi-based.


# 4. Ordered vs Unordered (Kenapa Penting)
    # Python 3.7 ke atas → ordered
    # Artinya: urutan input = urutan output
    # Tapi tetap tidak bisa diakses pakai index

# Walaupun urut, tetap tidak bisa thisdict[0]
# Ini akan ERROR


# 📌 Ringkasnya
    # Urut ≠ bisa di-index. Jangan kebalik.

# 5. Changeable (Bisa Diubah)
# Mengubah value
thisdict["year"] = 2020

# Menambah item baru
thisdict["color"] = "red"

print(thisdict)

# 📌 Dictionary fleksibel. Cocok buat data dinamis.



6. Duplicate Key (Ini Sering Ngejebak)
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020  # Ini nimpah yang di atas
}

print(thisdict)


# 📌 Yang terjadi
    # Python ambil key terakhir
    # 1964 lenyap tanpa pamit

7. Panjang Dictionary
# Menghitung jumlah item (key)
print(len(thisdict)) # Output: 3

# 📌 Yang dihitung itu jumlah key, bukan value.

# 8. Tipe Data dalam Dictionary

# Value bisa apa aja:
    #     string
    #     int
    #     boolean
    #     list
    #     bahkan dictionary lagi

thisdict = {
    "brand": "Ford",
    "electric": False,
    "year": 1964,
    "colors": ["red", "white", "blue"]
}

print(thisdict) # Output: {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue']}

# 📌 Dictionary itu fleksibel tapi jangan sembrono, nanti lu sendiri yang pusing.

9. Mengecek Tipe Data Dictionary
print(type(thisdict))
# Output: <class 'dict'>

# 📌 Python nganggep dictionary itu object bertipe dict.


# 10. Membuat Dictionary Pakai dict() 
# Alternatif kalau mau gaya “lebih formal”.

# Membuat dictionary dengan constructor dict()
thisdict = dict(
    name="John",
    age=36,
    country="Norway"
)

print(thisdict)

# 📌 Biasanya dipakai di kode yang lebih rapi atau dynamic.



# RINGKASAN CEPAT 
    # Dictionary = key : value
    # Akses pakai key, bukan index
    # Ordered tapi tidak indexed
    # Bisa diubah
    # Key tidak boleh duplikat
    # Cocok buat data berlabel

# KONTEKS BESAR: PYTHON COLLECTIONS
# Tipe	Urut	Bisa Diubah	Duplikat	Akses
# List	Ya	Ya	Ya	Index
# Tuple	Ya	Tidak	Ya	Index
# Set	Tidak	Semi	Tidak	Loop
# Dictionary	Ya (≥3.7)	Ya	Key tidak	Key

# 📌 Rule 
    # Data berurutan → list / tuple
    # Data unik → set
    # Data berlabel → dictionary