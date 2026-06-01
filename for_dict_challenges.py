# Задание 1
# Дан список учеников, нужно посчитать количество повторений каждого имени ученика
# Пример вывода:
# Вася: 1
# Маша: 2
# Петя: 2
from collections import Counter
students = [
    {'first_name': 'Вася'},
    {'first_name': 'Петя'},
    {'first_name': 'Маша'},
    {'first_name': 'Маша'},
    {'first_name': 'Петя'},
]

names = [student['first_name'] for student in students]
names_count = Counter(names)

for name, number_of_repetition in names_count.items():
    print(f'{name}: {number_of_repetition}')

print()
# Задание 2
# Дан список учеников, нужно вывести самое часто повторящееся имя
# Пример вывода:
# Самое частое имя среди учеников: Маша
students = [
    {'first_name': 'Вася'},
    {'first_name': 'Петя'},
    {'first_name': 'Маша'},
    {'first_name': 'Маша'},
    {'first_name': 'Оля'},
]

names = [student['first_name'] for student in students]
names_count = Counter(names)
most_popular_name = names_count.most_common()[0][0]
print(f'Самое частое имя среди учеников: {most_popular_name}')

print()
# Задание 3
# Есть список учеников в нескольких классах, нужно вывести самое частое имя в каждом классе.
# Пример вывода:
# Самое частое имя в классе 1: Вася
# Самое частое имя в классе 2: Маша

school_students = [
    [  # это – первый класс
        {'first_name': 'Вася'},
        {'first_name': 'Вася'},
    ],
    [  # это – второй класс
        {'first_name': 'Маша'},
        {'first_name': 'Маша'},
        {'first_name': 'Оля'},
    ],[  # это – третий класс
        {'first_name': 'Женя'},
        {'first_name': 'Петя'},
        {'first_name': 'Женя'},
        {'first_name': 'Саша'},
    ],
]

for number_of_class in range(len(school_students)):
    current_class = school_students[number_of_class]
    names = [student['first_name'] for student in current_class]
    names_count = Counter(names)
    for name, number_of_repetition in names_count.items():
        most_popular_name = names_count.most_common()[0][0]
    print(f'Самое частое имя в классе {number_of_class+1}: {most_popular_name}')


print()
# Задание 4
# Для каждого класса нужно вывести количество девочек и мальчиков в нём.
# Пример вывода:
# Класс 2a: девочки 2, мальчики 0 
# Класс 2б: девочки 0, мальчики 2

school = [
    {'class': '2a', 'students': [{'first_name': 'Маша'}, {'first_name': 'Оля'}]},
    {'class': '2б', 'students': [{'first_name': 'Олег'}, {'first_name': 'Миша'}]},
    {'class': '2в', 'students': [{'first_name': 'Даша'}, {'first_name': 'Олег'}, {'first_name': 'Маша'}]},
]
is_male = {
    'Олег': True,
    'Маша': False,
    'Оля': False,
    'Миша': True,
    'Даша': False,
}

for info in school:
    name_of_class = info['class']
    students = info['students']

    count_of_male = 0
    count_of_female = 0

    for student in students:
        name = student['first_name']
        if is_male[name]:
            count_of_male += 1
        else:
            count_of_female += 1
    print(f'Класс {name_of_class}: девочки {count_of_female}, мальчики {count_of_male}')

print()
# Задание 5
# По информации о учениках разных классов нужно найти класс, в котором больше всего девочек и больше всего мальчиков
# Пример вывода:
# Больше всего мальчиков в классе 3c
# Больше всего девочек в классе 2a

school = [
    {'class': '2a', 'students': [{'first_name': 'Маша'}, {'first_name': 'Оля'}]},
    {'class': '3c', 'students': [{'first_name': 'Олег'}, {'first_name': 'Миша'}]},
]
is_male = {
    'Маша': False,
    'Оля': False,
    'Олег': True,
    'Миша': True,
}

name_of_class_with_max_boys = ''
name_of_class_with_max_girls = ''
max_boys_ever = 0
max_girls_ever = 0

for info in school:
   name_of_class = info['class']
   students = info['students']
   count_of_male = 0
   count_of_female = 0
  
   for student in students:
       name = student['first_name']
       if is_male[name] == True:
           count_of_male += 1  
       else:
           count_of_female += 1  
          
   if count_of_male > max_boys_ever:
       name_of_class_with_max_boys = name_of_class
       max_boys_ever = count_of_male
      
   if count_of_female > max_girls_ever:
       name_of_class_with_max_girls = name_of_class
       max_girls_ever = count_of_female
       
print(f'Больше всего мальчиков в классе {name_of_class_with_max_boys}')
print(f'Больше всего девочек в классе {name_of_class_with_max_girls}')

