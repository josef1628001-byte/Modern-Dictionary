new_dict = {
    "LOL" : "Tertawa.",
    "CRINGE" : "Aneh atau memalukan.",
    "CREEPY" : "Menakutkan atau tidak menyenangkan."
}

word = input("Kata apa yang tidak kamu ketahui? ").upper()

if word in new_dict.keys():
    print(new_dict[word])
else:
    print("Kata tidak ditemukan.")
