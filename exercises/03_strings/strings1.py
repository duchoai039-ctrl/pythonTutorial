# I AM NOT DONE

# Strings are sequences of characters indexed from 0. Python adds two things
# many languages lack: NEGATIVE indices (count from the end) and SLICING.
#
#   s[0]      first character
#   s[-1]     last character   (no len(s) - 1 needed)
#   s[1:4]    characters 1, 2, 3   (start inclusive, stop EXCLUSIVE)
#   s[:3]     first three          s[3:]  from index 3 to the end
#   s[::-1]   the whole string, reversed
#
# TASK: given word = "python", set:
#   1. `first` to its first character.
#   2. `last` to its last character (use a NEGATIVE index).
#   3. `middle` to the slice "yth" (indices 1 through 3).
#   4. `reversed_word` to the whole word reversed.

word = "python"
# first = ...
# last = ...
# middle = ...
# reversed_word = ...


assert first == "p", f'first should be "p", got {first!r}'
assert last == "n", f'last should be "n", got {last!r}'
assert middle == "yth", f'middle should be "yth", got {middle!r}'
assert reversed_word == "nohtyp", f'reversed_word should be "nohtyp", got {reversed_word!r}'
print("strings1 ok")
