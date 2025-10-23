import random 

masbrow_location = random.randint(1,4)

say_welcome = "Welcome To MasBrow"

print("------------ 👑 👑 -----------")
print(f"----- {say_welcome} -----")
print("------------ 👑 👑 -----------")


user_input = input("Masukan Nama Kamu: ")
print()

print(f'''Selamat Datang {user_input} di Game MasBro
(_) | (_) | (_) | (_) ''')

user_choose = int(input("Teradapat 4 Lubang. Coba tebaklah dimana MasBrow Berada? <1 | 2 | 3 | 4>: "))

confirm = input(f"Apakah Kamu Yakin Dengan Jawaban Kamu Yaitu {user_choose}? [y/n]")
if confirm == "n":
    print("Kamu Keluar Dari Program")
    exit()
elif confirm == "y":
    if user_input == masbrow_location:
        print(f"Jawaban Kamu Benarrrr, MasBrow Berada di {masbrow_location}")
    else:
        print(f"Jawaban Kamu Kurang Tepat, Karena MasBrow Berada di lubang {masbrow_location}")
else: 
    print("Jawaban Kamu Tidak Sesuai dengan Apa yang Diinginkan, Silahkan ulangi program")
    exit()