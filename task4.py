alph = "авбгдеёжзиклмнопрстуфхцчшщьъыэюя., -!"
alph_lenth = len(alph)

with open("key", encoding='utf-8') as k_file:
    key = [i for i in k_file.read().lower() if i in alph]
    key_len = len(key)

with open("message.txt", encoding='utf-8') as m_file:
    message_list = list(m_file.read().lower())

j = 0
k = 0
while j < len(message_list):
    if message_list[j] in alph:
        index = (alph.find(message_list[j]) + alph.find(key[k % key_len])) % alph_lenth
        message_list[j] = alph[index]
        k += 1
    j += 1

res = ''.join(message_list)
total = sum(res.count(letter) for letter in alph)
result = {letter: f'{res.count(letter) / total:.5%}' for letter in alph}
print(result)
