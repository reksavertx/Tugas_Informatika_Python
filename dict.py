# Belajar Tipe Data DIctionary
 
ktp = {
    "nama":"Manusia",
    "NIK" : 1234567890,
    "alamat" : "bumi"}

for key, value in ktp.items() :
    print(f"{key} = {value}")

print("\n")

ktp["nama"] = "Robot"
ktp["alamat"] = "mars" # <----- cara manipulasi dict

del  ktp["alamat"] # <---- cara hapus dict

for key, value in ktp.items() :
    print(f"{key} = {value}")

