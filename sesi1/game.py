import random #berfungsi untuk mengacak nilai variabel

MasBrow_location = random.randint(1,4)

print("-------------------------")
print("--- WELCOME TO MASBRO ---")
print("-------------------------")


input_name = input("Masukan nama anda: ")
print(f"Hallo Selamat datang {input_name} di Game MasBrow!!!")

print("")

print(f'''Terdapat Beberapa lubang di bawah ini,
(_) | (_) | (_) | (_)''')

choose_masbrow = int(input(f'''di lubang manakah MasBrow Berada? < 1 | 2 | 3 | 4 > : '''))

confirm = input("Apakah kamu yakin dengan jawaban kamu? [y/n]? ")

while True:
    if confirm == "y":
        break
    elif confirm == "n":
        print("Tidak yakin?Coba lagi")
        choose_masbrow = int(input(f'''Terdapat Beberapa lubang di bawah ini,
(_) | (_) | (_) | (_)
di lubang manakah MasBrow Berada? < 1 | 2 | 3 | 4 > : '''))
        confirm = input("Apakah kamu yakin dengan jawaban kamu? [y/n]? ")
    else:
        print("Jawaban anda tidak sesuai dengan apa yang diminta!!!")
        exit()

print()        

answer = print(f"Kamu memilih lubang {choose_masbrow}")

if choose_masbrow == MasBrow_location:
    print(f"Jawaban Kamu Benar, MasBrow Berada di Lubang {MasBrow_location}")
else :
    print(f"Jawaban Kamu Salah, Karena MasBrow Berada di Lubang {MasBrow_location}")