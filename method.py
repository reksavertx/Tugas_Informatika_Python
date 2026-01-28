# Belajar membuat Method / Function

nama = []

# membuat fungsi print nama
def print_nama():
    print("+"*7)
    for i in nama:
        print(i)

nama.append("joko")
print_nama()

nama.append("hasan")
print_nama()

nama.append("bowo")
print_nama()

nama.append("theo")
print_nama()
