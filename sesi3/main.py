import random 
from librs import say_welcome


say_welcome("Welcome To MasBrow")

user_input = input("Masukan Nama Kamu: ")
# Looping
while user_input == "":
    user_input = input("Anda wajib memasukan nama: ")

print()


while True:
    masbrow_location = random.randint(1,4)

    bentuk_goa = "(_)"
    goa_kosong = [bentuk_goa] * 4
    goa= goa_kosong.copy()

    print(f'''Selamat Datang {user_input} di Game MasBro''')

    goa[masbrow_location - 1] = "(>_<)"
    print(" | ".join(goa_kosong))

    user_choose = int(input("Teradapat 4 Lubang. Coba tebaklah dimana MasBrow Berada? <1 | 2 | 3 | 4>: "))
    print()

    confirm = input(f"Apakah Kamu Yakin Dengan Jawaban Kamu Yaitu {user_choose}? [y/n]: ")

    if confirm == "n":
        print("Kamu Keluar Dari Program")
        exit()
    elif confirm == "y":
        if user_choose == masbrow_location:
            print(f'''{" | ".join(goa)} 
Jawaban Kamu Benarrrr, MasBrow Berada di {masbrow_location}''')
        else:
            print(f'''{" | ".join(goa)}
Jawaban Kamu Kurang Tepat, Karena MasBrow Berada di lubang {masbrow_location}''')
    else: 
        print("Jawaban Kamu Tidak Sesuai dengan Apa yang Diinginkan, Silahkan ulangi program")
        exit()

    play_Again = input("Apakah Kamu Ingin melanjutkan game? [y/n]")
    if play_Again == "n":
        break

print("Program Selelsai")