# Solution
raw = "   Hello, World!   "
cleaned = raw.strip()
lowered = cleaned.lower()
starts = cleaned.startswith("Hello")

assert cleaned == "Hello, World!", f'cleaned should be "Hello, World!", got {cleaned!r}'
assert lowered == "hello, world!", f'lowered should be "hello, world!", got {lowered!r}'
assert starts is True, "cleaned should start with 'Hello'"
print("strings3 ok")
