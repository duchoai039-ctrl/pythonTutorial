# I AM NOT DONE

# Importing a file RUNS it top to bottom. Code that should run ONLY when the
# file is executed directly (and NOT when some other file imports it) goes under
# this guard:
#
#   if __name__ == "__main__":
#       main()
#
# Run directly, the special variable __name__ equals "__main__". When imported,
# __name__ is the module's name instead. This is how a file can be both a
# reusable module and a runnable script.
#
# TASK: set `ran_as_script` to True, but only INSIDE an
# `if __name__ == "__main__":` block. The watcher runs this file directly, so
# the block executes and the assert passes.

ran_as_script = False
# if __name__ == "__main__":
#     ran_as_script = ...


assert ran_as_script is True, "set ran_as_script inside the __main__ guard"
print("mod4 ok")
