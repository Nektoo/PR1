integer_num = 10
float_num = 3.14
string_text = "Hello World"
my_list = [1, 2, 3, 4, 5]
my_dict = {"a": 1, "b": 2}

print("Ціле число:", integer_num)
print("Дробоне число:", float_num)
print("Рядок:", string_text)
print("Список:", my_list)
print("Словник:", my_dict)

number = 7
if number % 2 == 0:
    print(number, "— парне число")
else:
    print(number, "— непарне число")

for item in my_list:
    print("Елемент списка:", item)

counter = 0
while counter < 5:
    print("Счётчик:", counter)
    counter += 1

def process_number(x):
    print("Введено:", x)
    return x + 1

result = process_number(10)
print("Результат:", result)