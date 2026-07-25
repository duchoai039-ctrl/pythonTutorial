# I AM NOT DONE

# One handler can catch several exception types — list them in a tuple:
#
#   except (KeyError, IndexError):
#       ...
#
# Looking up a missing dict key raises KeyError; indexing past the end of a
# list raises IndexError.
#
# TASK: try to read data["items"][5]. If EITHER a KeyError or an IndexError
# happens, set `value` to "missing"; otherwise `value` is whatever was found.

data = {"items": [10, 20]}
# try:
#     value = data["items"][5]
# except ...:
#     value = "missing"


assert value == "missing", f'index 5 is out of range, expected "missing", got {value!r}'
print("err3 ok")
