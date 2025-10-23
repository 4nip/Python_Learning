import random 

masbrow_location = random.randint(1,4)

say_welcome = "Welcome To MasBrow"

print("------------ 👑 👑 -----------")
print(f"----- {say_welcome} -----")
print("------------ 👑 👑 -----------")

input_name = input("Masukan Nama anda: ")

print(f"Hallo {input_name}, selamat datang di MasBrow Game")

bentuk_goa = "(_)"
goa_kosong = [bentuk_goa]*4
goa = goa_kosong.copy()


goa[masbrow_location - 1] = "(>_<)"
print(" ". join(goa_kosong))


choose_user = int(input("Terdapat 4 lubang, Dimanakan MasBrow Berada? <| 1 | 2 | 3 | 4 |> : "))

confirm = input(f"Apakah kamu yakin dengan jawaban kamu yaitu {choose_user}? [y/n] : ")

if confirm == "n":
    print("Kamu Keluar Dari Program")
    exit()
elif confirm == "y":
    if choose_user == masbrow_location:
        print(f"{" ".join(goa)}\nJawaban Kamu benar, MasBrow Berada di {masbrow_location}")
    else:
        print(f"{" ".join(goa)}\nSayang sekali jawaban kamu salah, Karena MasBrow Berada di {masbrow_location}") 
else: 
    print("Jawaban Kamu Tidak Sesuai dengan Apa yang Diinginkan, Silahkan ulangi program")
    exit()







