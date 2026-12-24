"""Write a python program to validate 
strings like bit, but, bat, hit, hut, hat."""

import re

strings = ["bit", "but", "bat", "hit", "hut", "hat", "hello","hast"]

pattern = r'^[bh][iau]t$'

for string in strings:
    if re.match(pattern, string):
        print(string, "is valid")
    else:
        print(string, "is invalid")