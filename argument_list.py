# Belajar argument list atau args

def tambah(*angka):
    total = 0
    for i in angka:
        total+=i
    print(total)

tambah(5,34,43,535,353,343)

# case jika ingin menambahkan argument lain tetapi juga pakai args
# args taruh belakang

def kurang(x="",*angka):
    total = x
    for i in angka:
        total-=i
    print(total)

kurang(7000,5000,2032,143)
#             ^ ----->
#             |
#             |
#             |
#parameter args ditempatkan paling kanan / terakhir