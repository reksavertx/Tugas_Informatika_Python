# Membuat program menggunakan for loop, list dan input

banyak_data = int(input("Masukkan banyak data yang ingin diinputkan : "))

output = []
for data in range(0,banyak_data): #dimulai nol yaa
    #kita akan coba buat nested list
    data = []
    input_nama = input("Masukkan nama : ")
    input_profesi = input("masukkan profesi yang kamu inginkan : ")
    data.append(input_nama)
    data.append(input_profesi)
    output.append(data)
    print("\n")

print(output, "\n")

for nama in output:
    print(f"namaku {nama[0]}, Cita-citaku jadi {nama[1]}")

