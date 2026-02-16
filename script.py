import random

def generate_password(length, chars):

    for i in range(psw_count):
        password = ''
        password = random.sample(chars, length)
        print(*password, sep='')


digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'
chars = ''

while True:
    print('Вы вошли в генератор паролей. Введите следующие параметры:')

    chars = ''


    psw_count = int(input('Количество паролей '))
    psw_len = int(input('Длина каждого пароля '))
    psw_digits = int(input('Включать ли цифры в пароль? 1 - Да. 2 - Нет '))
    psw_uppercase_letters = int(input('Включать прописные буквы в пароль? 1 - Да. 2 - Нет '))
    psw_lowercase_letters = int(input('Включать строчные буквы в пароль? 1 - Да. 2 - Нет '))
    psw_punctuation = int(input('Включать символы в пароль? 1 - Да. 2 - Нет '))
    psw_idiot_chars = int(input('Исключать неоднозначные символы (il1Lo0O). 1 - Да. 2 - Нет '))



    if psw_digits == 1:
        chars += digits
    if psw_uppercase_letters == 1:
        chars += uppercase_letters
    if psw_lowercase_letters == 1:
        chars += lowercase_letters
    if psw_punctuation == 1:
        chars += punctuation
    if psw_idiot_chars == 1:
        chars_list = list(chars)
        for i in range(len(chars_list) -1, -1, -1):
            if chars_list[i] in 'il1Lo0O':
                chars_list.pop(i)
        chars = ''.join(chars_list)

    generate_password(psw_len, chars)
    print('Желаете продолжить? 1 - Да. 2 - Нет')
    person_choice = int(input())
    if person_choice == 1:
        continue
    else:
        print('Вы завершили работу')
        break