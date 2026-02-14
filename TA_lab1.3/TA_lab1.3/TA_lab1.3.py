#Приклад хеш-функції
passwerd = "12345678"
hash_pass = hash(passwerd)
print("Приклад хеш-функції для пароля (12345678)", hash_pass)

#Приклад хеш-таблиці
def hash_key(key, m):
        return hash(key) % m
m = 13;
hash_table = [None for _ in range(m)]

data_list = [
    (1, "John"),
    (2, "Alice"),
    (3, "Bob"),
    (4, "Charlie"),
    (5, "David"),
    (6, "Eve"),
    (7, "Frank"),
    (8, "Grace"),
    (9, "Heidi"),
    (10, "Ivan")
]

#Додавання
def add_person(id, name):
    index = hash_key(id, m)
    start_index = index
    while hash_table[index] is not None:
        key, value = hash_table[index]
        if key == id:
            hash_table[index] = (id, name)
            print(f"Оновити {name} з ІД {id}")
            return
        index = (index + 1) % m
        if index == start_index:
            print("Хеш таблиця переповнена")
            return
        hash_table[index] = (id, name)
        print(f"Додати {name} з ІД {id}")
    hash_table[index] = (id, name)
    print(f"Додано {name} з ІД {id}")

#Пошук 
def find_person(id):
    index = hash_key(id, m)
    start_index = index
    while hash_table[index] is not None:
        key, value = hash_table[index]
        if key == id:
            return value
        index = (index + 1) % m
        if index == start_index:
            break
    print(f"Людина з ІД {id} не знайдена")
    return None

#Видалення
def delete_person(id):
    index = hash_key(id, m)
    start_index = index
    while hash_table[index] is not None:
        key, value = hash_table[index]
        if key == id:
            hash_table[index] = None
            print(f"Видалити людину з ІД {id}")
            return
        index = (index + 1) % m
        if index == start_index:
            break
    print(f"Людина з ІД {id} не знайдена для видалення")

#Таблиця
def print_table():
    print("Хеш-таблиця:")
    for index, item in enumerate(hash_table):
        if item is not None:
            key, value = item
            print(f"Індекс {index}: ІД {key}, Ім'я {value}")
        else:
            print(f"Індекс {index}: Порожньо")
for id, name in data_list:
    add_person(id, name)

print_table()

print("Пошук ІД 1:", find_person(1))
print("Пошук ІД 0:", find_person(0))

print("Додаємо нову людину")
add_person(12, "Bill")
print_table()

print("Видаляємо людину ")
delete_person(2)
print_table()



