import math
from numpy import linalg

from constants import ALPHABET, SYMBOLS


def split_into_digit_ngrammas(text: str, key: list):
    ngrammas_list = []
    while len(text) % len(key) != 0:
        text += 'x'
    for index in range(1, len(text)):
        if (index + 1) % len(key[0]) == 0:
            ngrammas_list.append(text[(index + 1) - len(key[0]) : index + 1])
    return ngrammas_list


def letter_into_numbers_ngrammas(text: str, key: list) -> list:
    ngrammas_list = split_into_digit_ngrammas(text, key)
    ngramma_numbers = []
    ngrammas_numbers = []
    for ngramma in ngrammas_list:
        for letter in ngramma:
            ngramma_numbers.append(ALPHABET.index(letter))
        ngrammas_numbers.append(ngramma_numbers)
        ngramma_numbers = []
    return ngrammas_numbers


def check_keyboard(text):
    for i in text.lower():
        if i not in ALPHABET and i not in SYMBOLS:
                print('\nPerhaps, you are using the wrong keyboard. Change the language and try again')
                text = input()
                return check_keyboard(text)
        
    
def check_key(key):
    key_determinant = round(linalg.det(key)) % len(ALPHABET)
    if math.gcd(key_determinant, len(ALPHABET)) == 1:
        return key
    else: 
        print('\nRemember the GCD rules! The determinant of your matrix-key should have 1 as GCD with the number of the letters in your language.\nTry again:')
        key = input().split()
        return insert_the_key()
        

def opposite_digit(digit):
    counter = 1
    remainder = (counter * len(ALPHABET) + 1) % digit
    while remainder != 0:
        counter += 1
        remainder = (counter * len(ALPHABET) + 1) % digit
    o_digit = (counter * len(ALPHABET) + 1) // digit
    return o_digit


def adj_matrix(matrix):
    n = len(matrix)
    adj_matrix = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            minor = []
            for row in range(n):
                if row != i:
                    minor_row = []
                    for col in range(n):
                        if col != j:
                            minor_row.append(matrix[row][col])
                    minor.append(minor_row)
            cofactor = round(linalg.det(minor)) * (-1) ** (i + j)
            adj_matrix[i][j] = cofactor % len(ALPHABET)
    return adj_matrix


def opposite_matrix(matrix):
    result = linalg.matrix_transpose(adj_matrix(matrix)).tolist()
    opposite_determinant = opposite_digit(round(linalg.det(matrix)))
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            result[i][j] = (result[i][j] * opposite_determinant) % len(ALPHABET)
    return result


def insert_the_key():
    try:
        key = []
        while True:
            line = input().split()
            if line[0] == 'end':
                break
            int_line = [int(number) for number in line]
            key.append(int_line)
        for line in key:
            if len(line) != len(key):
                print('\nYour matrix-key should have an equal number of elements both in lines and rowes.\nTry again, considering the rules:')
                return insert_the_key()
        return key
    except ValueError or linalg.LinAlgError:
        print('\nSomething is definetely wrong. Are you trying to type something else instead of components of your key?\nTry again:')
        return insert_the_key()
    

def find_other_keys(k1: list, k2: list, text_ngrammas_numbers: list, option: int) -> list:
    keys = [k1, k2]
    key_length = len(k1)
    for number in range(2, len(text_ngrammas_numbers)):
        new_key = []
        for i in range(key_length):
            new_key_line = []
            for p in range(key_length):
                letter = 0
                for j in range(key_length):
                    if option == 1:
                        letter += keys[-2][i][j] * keys[-1][j][p]
                    elif option == 2:
                        letter += keys[-1][i][j] * keys[-2][j][p]
                new_key_line.append(letter % len(ALPHABET))
                letter = 0
            new_key.append(new_key_line)
            new_key_line = []
        keys.append(new_key)
        new_key = []
    return keys

