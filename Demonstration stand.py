digit_place_translations = {0:"нөл",100:"жүз",1000:"миң",1000000:"миллион"}

ones_translations = {0:"", 1:"бир", 2:"эки", 3:"үч", 4:"төрт", 5:"беш", 6:"алты", 7:"жети", 8:"сегиз", 9:"тогуз"}

tens_translations = {0:"",1:"он", 2:"жыйырма", 3:"отуз", 4:"кырк", 5:"элүү", 6:"алтымыш", 7:"жетимиш", 8:"сексен", 9:"токсон"}

number = int(input())


def nums_of_number(n, dpt, ot, tt):
    thousands = n // 1000
    hundreds = (n - thousands * 1000) // 100
    tens = (n - thousands * 1000 - hundreds * 100) // 10
    ones = (n - thousands * 1000 - hundreds * 100) % 10
    hun_of_th = thousands // 100
    tens_of_th = (thousands % 100) // 10
    ones_of_th = (thousands % 100) % 10

    print(thousands)
    print(hun_of_th)
    print(tens_of_th)
    print(ones_of_th)
    print(hundreds)
    print(tens)
    print(ones)

nums_of_number(number, digit_place_translations, ones_translations, tens_translations)