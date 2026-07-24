# # set (множество) - тип данных, который хранит данные в виде последовательности 
# # уникальных элементов. Изменяемый. Хранит данные в виде хеш-таблиц,
# # из-за чего порядок элементов может быть нелогичным.
# # set(данное) - функция которая превращает данное-последовательность в 
# # множество

# x = [1, 2, 2, 3, 4, 5, 5, 5]
# y = {5, 2, 44, 123, 2, 3, 5, 1, 0}

# print(x)
# print(y)

# # =================

# students = ["Адилет", "Акмат", "Акмат", "Байэл", "Байэл", "Адилет"]
# set_students = set(students)

# print(students)
# print(set_students)

# # =================

# # set.isdisjoint(other) - истина, если set и other не имеют общих элементов.
# products1 = {"Груша", "Яблоко", "Апельсин"}
# products2 = {"Молоко", "Яйца", "Шамоны", "Груша"}

# print( products1.isdisjoint(products2) )

# # set.issubset(other) или set <= other - все элементы set принадлежат other.
# # set.issuperset(other) или set >= other - аналогично.
# veggies = {"Огурец", "Помидор"}
# product_cart = {"Молоко", "Хлеб", "Огурец", "Помидор", "Зелень"}

# print( veggies.issubset(product_cart) )
# print( veggies <= product_cart )

# print( product_cart.issuperset(veggies) )
# print( product_cart >= veggies )

# # set.union(other, ...) или set | other | ... - объединение нескольких множеств.
# nums1 = {1, 2, 3}
# nums2 = {3, 4, 5}

# print( nums1.union(nums2) )
# print( nums1 | nums2 )

# # set.intersection(other, ...) или set & other & ... - пересечение.
# class_a = {"Адилет", "Акмат", "Байэл", "Атабек"}
# class_b = {"Эмир", "Никита", "Акмат", "Шамон", "Байэл"}

# print( class_a.intersection(class_b) )
# print( class_a & class_b )

# # set.difference(other, ...) или set - other - ... - множество из всех 
# # элементов set, не принадлежащие ни одному из other.

# # set.symmetric_difference(other); set ^ other - множество из элементов, 
# # встречающихся в одном множестве, но не встречающиеся в обоих.

# # set.copy() - копия множества.

# class_a = {"Адилет", "Акмат", "Байэл", "Атабек"}
# class_b = {"Эмир", "Никита", "Акмат", "Шамон", "Байэл"}

# print(class_a)
# print(class_b)

# print( class_a.difference(class_b) )
# print( class_a - class_b )

# print( class_a.symmetric_difference(class_b) )
# print( class_a ^ class_b )

# # set.add(elem) - добавляет элемент в множество.

# # set.remove(elem) - удаляет элемент из множества. 
# # KeyError, если такого элемента не существует.

# # set.discard(elem) - удаляет элемент, если он находится в множестве.

# # set.pop() - удаляет первый элемент из множества. Так как множества 
# # не упорядочены, нельзя точно сказать, какой элемент будет первым.

# # set.clear() - очистка множества.

# nums3 = {1, 2, 3, 44, 55, 100, 99}

# nums3.add(3)
# nums3.remove(2)
# nums3.discard(5)

# print(nums3)
# nums3.pop()
# nums3.pop()

# print(nums3)

# # frozenset - тоже самое что и set, но неизменяемый. Тип данных.
# x = frozenset({1, 2, 3, 4})
# print(x)

# # ===============
# l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
# t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
# s = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}
# f = frozenset({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12})

# print( l._sizeof_() )
# print( t._sizeof_() )
# print( s._sizeof_() )
# print( f._sizeof_() )


# # Задача №1

# w1 = {"Алекс", "Борис", "Виктор"}
# w2 = {"Борис", "Григорий", "Алекс"}
#             # &
# print(w1.intersection(w2))
#             # -
# print(w1.difference(w2))


# # Задача №2

# r1 = {"мука", "сахар", "яйца", "шоколад"}
# r2 = {"мука", "сахар", "яйца", "орехи"}
# print(r1.symmetric_difference(r2))


# # Задача №3

# catalog = {"Гарри Поттер", "Война и мир", "1984", "Мастер"}
# wanted = {"1984", "Гарри Поттер"}
# if catalog.isdisjoint(wanted) == False:
#     print(True, "/ Можно выдать")
# else:
#     print(False, "/ Не хватает книг")


# # Задача №4

# code = {10, 20, 30, 40, 50, 60}
# code.pop()
# code.pop()
# code.pop()
# code.add(99)
# print(code)