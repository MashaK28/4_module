string = input()
if string == string[::-1]:
    print('True')
else:
    print('False')
fromm = input("Введите исходную единицу (км, м, см, мм, mi, yd, ft, in): ")
to = input("Введите целевую единицу (км, м, см, мм, mi, yd, ft, in): ")
value = float(input(f"Введите значение для конвертации из {fromm} в {to}: "))
res = convert(value, fromm, to)
print(f"{value} {fromm} = {res} {to}")


