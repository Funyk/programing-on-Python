# Основні типи даних

a = "змінна з текстом"      
b = 1                      
b1 = 1.1                   

c = ["a", 1, 1.25, "Слово", a]   
d = {"a": "Слово", "b": 1, a: b} 
e = ("a", a)                    
f = {"ss", a}                   

print("a =", a)
print("b =", b)
print("b1 =", b1)
print("list c =", c)
print("dict d =", d)
print("tuple e =", e)
print("set f =", f)

print("Перша константа:", True)
print("Друга константа:", False)
print("Третя константа:", None)

print(f"Форматований вивід: {True}")

import sys
help("keywords")


print("abs(-12.5) =", abs(-12.5))
print("len(c) =", len(c))
print("type(a) =", type(a))

print(
    abs(-12.5),
    f"є рівним {abs(12.5)}",
    "і якщо порівняти то:",
    abs(-12.5) == abs(12.5)
)


letters = ["a", "b", "c"]

for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Цикл for завершився")

count = 0
while count < 3:
    print("while:", count)
    count += 1


from random import randint

A = randint(0, 1)

if A == 1:
    print(f"Значить A = {A}")
else:
    print("Але може бути що A = {}".format(A))


A = 0

try:
    print("Що буде якщо", 10 / A, "?")
except Exception as e:
    print("Невже це помилка >", e)
finally:
    print("О це так на тобі!")


with open("README.md", "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        print(f"{i})> {line.strip()}")



def a_b_func(a, b):
    return a, b

this_is_lambda = lambda first, age: f"Цей код написав: {first}, Мені {age} років"

print("Це просто функція:", a_b_func)
print("А це лямбда:", this_is_lambda)

print("Виклик лямбди:", this_is_lambda("Богдан", 20))
print(this_is_lambda(*a_b_func("Alex", 18)))
