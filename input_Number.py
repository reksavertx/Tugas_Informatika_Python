print("penjumlahan angka pertama dan kedua")
angka1 = int(input("masukkan angka pertamanya : ")) #harus menggunakan int() agar bisa dijumlahkan sebagai number (integer)
angka2 = int(input("masukkan angka keduanya : ")) # jika angka yang dimasukkan itu adalah angka koma, maka harus floar() bukan int()
hasil = angka1 + angka2
print(f"hasil dari {angka1} + {angka2} =  {hasil}")