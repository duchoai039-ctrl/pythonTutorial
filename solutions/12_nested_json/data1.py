# Solution
users = [{"name": "Ada", "age": 36}, {"name": "Bob", "age": 40}]
first_name = users[0]["name"]
second_age = users[1]["age"]

assert first_name == "Ada", f"got {first_name!r}"
assert second_age == 40, f"got {second_age!r}"
print("data1 ok")
