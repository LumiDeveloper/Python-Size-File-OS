f = open('input.txt', 'r')
fw = open('input.txt', 'w+')
w = open('output.txt', 'w')

x = f.readline()

print ('Привет! Это очень полезная и в свою очередь опасная программа.')
print ('Она умеет выводить текст в очень больших количествах. Нужно лишь попросить её.')
print ('Ну и конечно дать ей нужные вводные данные. Тестируйте на свой страх и риск!')
print (' ')

print ('1 - тип записи данных в input.txt (всегда запускаем первым)')
print ('2 - тип записи данных в output.txt (с множителем)')
print(' ')
tip = int(input('Выберите тип операции: '))


def input_text():
    print ('1 - тип записи данных в input.txt')
    print ('2 - тип записи данных в output.txt (с множителем)')
    print(' ')
    tip = int(input('Выберите тип операции: '))

    if tip == 1:
        input_text()
    if tip == 2:
        output_text()
    else:
        print ('Вы ввели неверный тип операции')

def output_text():
    b = int(input('Введите коэфициент вывода слова из input.txt. Лучше не указывать более 100.000: '))
    w.write(a * b)
    b = input('Цель завершена. Спасибо за использование!')
    exit
    
if tip == 1:
    a = input('Введите входное слово: ')
    fw.write(a)
    input_text()
if tip == 2:
    output_text()
else:
    print ('Вы ввели неверный тип операции')

