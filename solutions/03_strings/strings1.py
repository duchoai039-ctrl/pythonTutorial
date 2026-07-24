# Solution
word = "python"
first = word[0]
last = word[-1]
middle = word[1:4]
reversed_word = word[::-1]

assert first == "p", f'first should be "p", got {first!r}'
assert last == "n", f'last should be "n", got {last!r}'
assert middle == "yth", f'middle should be "yth", got {middle!r}'
assert reversed_word == "nohtyp", f'reversed_word should be "nohtyp", got {reversed_word!r}'
print("strings1 ok")
