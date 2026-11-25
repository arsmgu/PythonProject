"""import  sys
from sys import getrefcount

a = [i for i in range(-100, 300) if(getrefcount(i) > 2)]
print(a)
"""

count = 0
text = open("NI.txt").read()

alphabet = "abcdefghijklmnopqrstuvwxyz"
total = sum( sum(1 for char in text if char == letter) for letter in alphabet)
result = [f"{letter}:{sum(1 for char in text if char == letter)  / total:}" for letter in alphabet if text.count(letter) > 0]
print(result)


pari_result = [f"{letter_one + letter_two}:{sum (1 for i in range(len(text)) if text[i:i+2] == letter_one + letter_two) / total * 100:.2f}"
               for letter_one in alphabet for letter_two in alphabet
               if(text.count(letter_one + letter_two)) > 0]

print(pari_result)