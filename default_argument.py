# Belajar default argument

def say_hai(nama_depan="Manusia", nama_belakang=""): #untuk menambahkan default argument bisa parameter="value"---> bisa diisi string atau yang lain
    print(f"Hai {nama_depan} {nama_belakang} apa kabar hari ini ?")

say_hai("rano","rani")
say_hai("farrel", "ghozi")
say_hai("bowo") #jika tidak menggunakan last name, maka default akan menggantikannya
say_hai(nama_belakang="surono")# jika yang ingin ditambahkan hanya parameter nama_belakang