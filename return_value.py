# Belajar return value

def tambah(*angka_list):
    total = 0
    for i in angka_list:
        total+=i
    return total, angka_list

total, angka_list = tambah(5,34,43,535,353,343)

print(tambah(88686888,2332,3232,54456,757994,3643,86539794,32508965432123456784))
print(f" Hasil dari : {angka_list} adalah {total}") # ini menampilkan kode yang atasnya lagi yaa