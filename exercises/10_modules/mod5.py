# I AM NOT DONE

# A PACKAGE is a folder of modules, marked by an __init__.py file. You import
# from it with a dotted path:
#
#   from package.module import name
#
# The folder shapes/ next to this file is a package containing a `circle`
# module, which defines circle_area().
#
# TASK:
#   1. from shapes.circle import circle_area
#   2. set `a` to circle_area(2).

# from shapes.circle import ...
# a = ...


assert round(a, 3) == 12.566, f"circle_area(2) is ~12.566, got {a!r}"
print("mod5 ok")
