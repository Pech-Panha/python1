# utils_module.py
def is_even(n):
  return n % 2 == 0


def shout(text):
  return text.upper() + "!"


def average(values):
  if not values:
    return 0
  return sum(values) / len(values)