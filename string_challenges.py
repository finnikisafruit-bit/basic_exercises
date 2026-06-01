# Вывести последнюю букву в слове
word = 'Архангельск'
print(word[-1])

print()
# Вывести количество букв "а" в слове
word = 'Архангельск'
count = 0
for char in word.lower():
    if char == "а":
         count += 1
print(count)

print()
# Вывести количество гласных букв в слове
word = 'Архангельск'

str_of_vowel = 'аеёиоуыэюя'
count_of_vowel = 0
for char in word.lower():
     if char in str_of_vowel:
          count_of_vowel += 1
print(count_of_vowel)

print()
# Вывести количество слов в предложении
sentence = 'Мы приехали в гости'
list_of_sentence = sentence.split()

print(len(list_of_sentence))

print()
# Вывести первую букву каждого слова на отдельной строке
sentence = 'Мы приехали в гости'
list_of_sentence = sentence.split()
for word in list_of_sentence:
     print(word[0])

print()
# Вывести усреднённую длину слова в предложении
sentence = 'Мы приехали в гости'
list_of_sentence = sentence.split()
count_of_word = len(list_of_sentence)
length_of_word = 0
for word in list_of_sentence:
    length_of_word += len(word)

print(length_of_word/count_of_word)