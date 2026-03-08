print("Hello World.")

print("Watching the Video Lecture.")

def lb():
    print("_"*80)

def wb():
    print("~"*80)

lb()

print("""At minute forty two; Interesting to learn that Python was made by Guido van Rossum, 
and that python is pretty human readable. Taking a moment to read through his wikipedia page; 
impressive to see that he came out of retirement in 2020 and joined Microsoft. It was also 
pretty nice to see that Mister Rossum really did manage to make Python what he wanted to do
 as he proposed in 1999 by the time of 2019.""")
lb()

print("This my Second attempt at the Lab Six assignment, Intro to the Vigenere Cipher.")

# This is the start of Part one, Printing  Vigenere square:

def vigenere_header(alphabet):
    alpha_len = len(alphabet)
    print('|   ', end='')
    for i in range (alpha_len):
        print(f'| {alphabet[i % alpha_len]}', end=' ')
    print('|')
    print(f"{'|---'*(alpha_len + 1)}|")

def vigenere_sq(alphabet):
    alpha_len = len(alphabet)
    vigenere_header(alphabet)
    for shift in range(alpha_len):
        for i in range(alpha_len):
            if i == 0:
                c = alphabet[(i + shift) % alpha_len]
                print(f'| {c}', end=' ')
                print(f'| {c}', end=' ')
            else:
                print(f'| {alphabet[(i + shift) % alpha_len]}', end=' ')
        print("|")

alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

vigenere_sq(alphabet) # this is the end of printing the Vigenere square part one.

wb()

#This is the start of the Part Two, Encryption

def letter_to_index(letter, alphabet:str):
    return alphabet.lower().index(letter.lower())

def index_to_letter(index, alphabet):
    if 0 <= index < len(alphabet):
        return alphabet[index]
    return ''

def vigenere_index(key_letter, plaintext_letter, alphabet):
    return (letter_to_index(key_letter, alphabet) +
            letter_to_index(plaintext_letter, alphabet)) % len(alphabet)

def encrypt_vigenere(key, plaintext, alphabet):
    cipher_text = ''
    counter = 0
    for c in plaintext:
        if c == ' ':
            cipher_text += ' '
        elif (c.upper() in alphabet):
            cipher_text += index_to_letter(vigenere_index(key[counter%len(key)], c, alphabet), alphabet)
            counter += 1
    return cipher_text


key = 'BLUESMURF'
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
message = 'Hello World, I am here'

print(letter_to_index('H', alphabet))
print(index_to_letter(7, alphabet))
print(
    index_to_letter(
    vigenere_index('B', 'H', alphabet), alphabet)

)

wb()
# at hour two, minute twenty-five: "That's why it's recorded" - These videos are very helpful.
print(encrypt_vigenere(key, message, alphabet))
# took two passes over my code because my encrypted output was not the same as in the video
# lecture, and it ended up being incorrect because I had misspelled the key. I first typed in
# BLUESMIRF, but the example used was BLUESMURF.

wb()