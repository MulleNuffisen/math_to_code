from math import pi

from math_functions import l, s, f, g, h


assert l(3, 4) == 5
assert l(0, 6) == 6
print("1-1 passed")

assert s(-7) == 7
assert s(4) == 4
print("1-2 passed")

assert f(1) == 1
assert f(2) == 2.5
print("1-3 passed")

assert g(1) == 4
assert g(2) == 17
assert g(3) == 126
print("1-4 passed")

# Round the results to allow for small errors from sin and cos.
assert round(h(0, 1, 3), 6) == 0
assert round(h(pi / 2, 1, 3), 6) == 4
print("1-5 passed")
