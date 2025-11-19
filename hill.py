from constants import ALPHABET
from sub_func import letter_into_numbers_ngrammas

def hill(text: str, key: list, option: int) -> str:
    text_ngrammas_numbers = letter_into_numbers_ngrammas(text, key)
    ciphertext_ngrammas_numbers = []
    ciphertext_ngramma = []
    letter = 0
    for text_ngramma in text_ngrammas_numbers:
        for i in range(len(key)):
            for j in range(len(key)):
                letter += key[i][j] * text_ngramma[j]
            ciphertext_ngramma.append(letter % len(ALPHABET))
            letter = 0
        ciphertext_ngrammas_numbers.append(ciphertext_ngramma)
        ciphertext_ngramma = []

    cipher_text = ''
    for ngramma_numbers in ciphertext_ngrammas_numbers:
        for number in ngramma_numbers:
            cipher_text += str(ALPHABET[number])
    return cipher_text.upper()


