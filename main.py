import string

alphabet = string.ascii_lowercase
alphabet_list = list(alphabet)
shift = int(input("type your shift value\n"))
direction = input("Type encode or decode\n")
text = input("Type the text which you want to encode or decode\n")


def ceaser_cipher(text, shift, direction):
    if direction == "decode":
        shift *= -1
    new_word = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position + shift) % 26
            new_letter = alphabet[new_position]
            new_word += new_letter

        else:
            new_word += letter

    print(f"the new {direction}ed message is {new_word}")


ceaser_cipher(text=text,shift=shift,direction=direction)
