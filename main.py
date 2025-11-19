from numpy import linalg
import numpy as np

from hill import hill
from hill_recurrent import hill_recurrent
from sub_func import check_key, check_keyboard, opposite_matrix, insert_the_key, letter_into_numbers_ngrammas, find_other_keys

while True:
    print('\nEnter the text which you want to encrypt/decrypt:')
    text = input()

    check_keyboard(text)

    if text == 'stop':
        break

    print('\nChoose the operation:\n1. Encryption\n2. Decryption\n(Enter a number between 1 and 2)')
    option = input()

    if option == '1':
        print('\nChoose your encryption type:\n1. Hill\n2. Hill Recurrent\n(Enter only 1 or 2)')
        cipher_type = input()

        if cipher_type == '1':
            print("\nEnter the key:")
            non_tested_key = insert_the_key()
            key = check_key(non_tested_key)
            print('\nCiphertext: ', hill(text.lower(), key, 1))
            
        elif cipher_type == '2':
            print("\nEnter the first key:")
            non_tested_key1 = insert_the_key()
            key1 = check_key(non_tested_key1)
            text_ngrammas_numbers = letter_into_numbers_ngrammas(text.lower(), key1)
            print("\nEnter the second key:")
            non_tested_key2 = insert_the_key()
            key2 = check_key(non_tested_key2)
            keys = find_other_keys(key1, key2, text_ngrammas_numbers, 1)
            if len(key1) != len(key2):
                print('Your keys do not have equal sizes, correct your keys and try again:')
                # скорректировать, ибо я до сих пор хз, как тут юзать цикл
            print('\nCiphertext: ', hill_recurrent(text_ngrammas_numbers, keys))

        else:
            print('\nThis option is not available')
    
    elif option == '2':
        print('\nChoose your encryption type:\n1. Hill\n2. Hill Recurrent\n(Enter only 1 or 2)')
        cipher_type = input()

        if cipher_type == '1':
            print('\nEnter the key:')
            non_tested_key = insert_the_key()
            key = check_key(non_tested_key)
            key_inversed = opposite_matrix(key)
            print('\nText: ', hill(text.lower(), key_inversed, 2))

        elif cipher_type == '2':
            print("\nEnter the first key:")
            non_tested_key1 = insert_the_key()
            key1 = check_key(non_tested_key1)
            text_ngrammas_numbers = letter_into_numbers_ngrammas(text, key1)
            print("\nEnter the second key:")
            non_tested_key2 = insert_the_key()
            key2 = check_key(non_tested_key2)
            if len(key1) != len(key2):
                print('Your keys do not have equal sizes, correct your keys and try again:')
                # скорректировать, ибо я до сих пор хз, как тут юзать цикл
            keys = find_other_keys(opposite_matrix(key1), opposite_matrix(key2), text_ngrammas_numbers, 2)
            print('\nText: ', hill_recurrent(text_ngrammas_numbers, keys))

        else:
            print('\nThis option is not available.')
    
    else:
        print('\nThis option is not available.')

