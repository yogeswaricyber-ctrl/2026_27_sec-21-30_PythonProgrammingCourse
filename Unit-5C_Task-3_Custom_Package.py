import os

os.makedirs("mypackage", exist_ok=True)

with open("mypackage/__init__.py", "w") as f:
    pass

with open("mypackage/add.py", "w") as f:
    f.write("def addition(a, b):\n    return a + b\n")

with open("mypackage/sub.py", "w") as f:
    f.write("def subtraction(a, b):\n    return a - b\n")

from mypackage.add import addition
from mypackage.sub import subtraction

print("Addition:", addition(20, 10))
print("Subtraction:", subtraction(20, 10))