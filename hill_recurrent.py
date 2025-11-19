from constants import ALPHABET
from sub_func import find_other_keys

def hill_recurrent(text_ngrammas_numbers: list, keys: list) -> str:
    key1 = keys[0]
    key2 = keys[1]
    ciphertext_ngrammas_numbers = []
    ciphertext_ngramma = []
    letter = 0
    for p in range(len(text_ngrammas_numbers)):
        for i in range(len(key1)):
            for j in range(len(key1)):
                letter += keys[p][i][j] * text_ngrammas_numbers[p][j]
            ciphertext_ngramma.append(letter % len(ALPHABET))
            letter = 0
        ciphertext_ngrammas_numbers.append(ciphertext_ngramma)
        ciphertext_ngramma = []

    cipher_text = ''
    for ngramma_numbers in ciphertext_ngrammas_numbers:
        for number in ngramma_numbers:
            cipher_text += str(ALPHABET[number])
    return cipher_text.upper()