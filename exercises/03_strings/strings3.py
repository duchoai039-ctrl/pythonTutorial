# I AM NOT DONE

# A handful of everyday string methods (all return new values, none mutate):
#
#   .strip()            remove surrounding whitespace
#   .lower() / .upper() change case
#   .replace(a, b)      replace every occurrence of a with b
#   .startswith(x)      -> bool
#
# Methods chain: "  Hi ".strip().lower() works left to right.
#
# TASK: given raw = "   Hello, World!   ":
#   1. Set `cleaned` to raw with the surrounding whitespace removed.
#   2. Set `lowered` to `cleaned` in lowercase.
#   3. Set `starts` to whether `cleaned` starts with "Hello".

raw = "   Hello, World!   "
# cleaned = ...
# lowered = ...
# starts = ...


assert cleaned == "Hello, World!", f'cleaned should be "Hello, World!", got {cleaned!r}'
assert lowered == "hello, world!", f'lowered should be "hello, world!", got {lowered!r}'
assert starts is True, "cleaned should start with 'Hello'"
print("strings3 ok")
