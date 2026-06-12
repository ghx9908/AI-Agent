from user_utils import format_user
import pathlib as pl
from math import sqrt
import math as mt

user = {"name": "Tom", "age": 18}
print(format_user(user))

print(sqrt(16))

print(mt.ceil(4.5))



path = pl.Path("readme.md")
print(path.exists())