# PYTHON DICTIONARY – FULL PRACTICAL GUIDE

# # 1. Access Item (Ambil Data)
# a. Akses pakai key (cara normal)
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

# Mengambil value berdasarkan key
print(thisdict["brand"])  # Ford


# Catatan penting:
# Kalau key tidak ada, ini bakal ERROR
# Cocok kalau lu yakin datanya ada

# # b. Akses pakai get() (lebih aman)
# Mengambil value dengan cara aman
print(thisdict.get("model"))      # Mustang
print(thisdict.get("color"))      # None (tidak error)

# 📌 get() dipakai di dunia nyata, backend, data dari user, API, dll.

# 2. Add Item (Tambah Data)
# Menambah item baru
thisdict["color"] = "red"

print(thisdict) # Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'red'}

# 📌 Kalau key belum ada → ditambah
# 📌 Kalau key sudah ada → ditimpa

# 3. Change Item (Ubah Data)
# Mengubah value yang sudah ada
thisdict["year"] = 2020

print(thisdict) # Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red'}

# 📌 Add dan Change itu mekanismenya sama, beda niat doang.

# 4. Update Dictionary (Tambah / Ubah Banyak Sekaligus)
# Update beberapa item sekaligus
thisdict.update({
    "engine": "V8",
    "electric": False
})

print(thisdict) # Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red', 'engine': 'V8', 'electric': False}

# 📌 Lebih rapi daripada satu-satu.


# 5. Copy Dictionary (PENTING)
# a. copy()
# Membuat salinan dictionary
newdict = thisdict.copy()

print(newdict)# Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red', 'engine': 'V8', 'electric': False}

# b. dict() constructor
# Cara lain copy dictionary
newdict = dict(thisdict)
print(newdict) # Output: {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red', 'engine': 'V8', 'electric': False}
# 📌 Jangan pakai = langsung
# Itu bukan copy, itu cuma duplikat referensi. Neraka debugging.

# 6. Loop Dictionary
# a. Loop key
for key in thisdict:
    print(key) # Output: brand, model, year, color, engine, electric


# b. Loop value
for value in thisdict.values():
    print(value) # Output: Ford, Mustang, 2020, red, V8, False

# c. Loop key & value (PALING SERING DIPAKAI)
for key, value in thisdict.items():
    print(key, ":", value) # Output: brand : Ford, model : Mustang, year : 2020, color : red, engine : V8, electric : False

# 📌 items() = standar industri. Biasain.

# 7. Remove Item (Hapus Data)
# a. pop() – hapus berdasarkan key
# Menghapus item dengan key
thisdict.pop("model")

print(thisdict) # Output: {'brand': 'Ford', 'year': 2020, 'color': 'red', 'engine': 'V8', 'electric': False}

# b. popitem() – hapus item terakhir
# Menghapus item terakhir (Python >= 3.7)
thisdict.popitem() 

print(thisdict) # Output: {'brand': 'Ford', 'year': 2020, 'color': 'red', 'engine': 'V8'}

# c. del – hapus item atau seluruh dictionary
# Menghapus item tertentu
del thisdict["year"]

# Menghapus dictionary sepenuhnya
# del thisdict

# d. clear() – kosongkan isi dictionary
# Mengosongkan dictionary
thisdict.clear()

print(thisdict)  # {}

# 8. Nested Dictionary (Dictionary di dalam Dictionary)
# Ini materi naik level. Dipakai di JSON, database, API response.

# Nested dictionary
cars = {
    "car1": {
        "brand": "Ford",
        "model": "Mustang",
        "year": 1964
    },
    "car2": {
        "brand": "Tesla",
        "model": "Model S",
        "year": 2022
    }
}

# Akses data nested
print(cars["car2"]["brand"])  # Tesla

# 📌 Polanya:
# dict -> key -> key -> value
# Kalau nyasar, berarti lu salah layer.


# RINGKASAN SUPER PADAT (BUAT CEPAT INGAT)
    # Akses data → dict[key] atau get()
    # Tambah / ubah → dict[key] = value
    # Update banyak → update()
    # Copy aman → copy() / dict()
    # Loop standar → items()
    # Hapus data → pop(), del, clear()
    # Data kompleks → nested dictionary