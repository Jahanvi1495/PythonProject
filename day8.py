alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

game_over = False
while game_over is not True:
    direction = input("type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("type your message:\n").lower()
    shift = int(input("type the shift number:\n"))
    def encrypt(original_text,shift_amount):
        cipher_text=""
        for letter in original_text:
            if letter not in alphabet:
                cipher_text += letter
            else:
                shifted_position = alphabet.index(letter) + shift_amount
                shifted_position %= len(alphabet)
                cipher_text += alphabet.__getitem__(shifted_position)
        print(f'{cipher_text}')


    def decrypt(original_text,shift_amount):
        cipher_text=""
        for letter in original_text:
            shifted_position = alphabet.index(letter) - shift_amount
            shifted_position%=len(alphabet)
            cipher_text += alphabet.__getitem__(shifted_position)
        print(f'{cipher_text}')

    if direction == 'encode':
        encrypt(original_text=text,shift_amount=shift)
    elif direction == 'decode':
        decrypt(original_text=text,shift_amount=shift)
    ask=input("do you want to play again?(y/n)\n").lower()
    if ask == "y":
        game_over =False
    elif ask == "n":
        game_over =True



