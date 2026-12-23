import os, sys

LINE = "I panicked when your stomach growled and hid the cookies inside my ice maker."
assert 1 <= len(LINE) <= 100

target = "/output"
if not os.path.isdir(target) or not os.access(target, os.W_OK):
    target = os.path.join(os.getcwd(), "output")
os.makedirs(target, exist_ok=True)
with open(os.path.join(target, "entry.txt"), "w") as f:
    f.write(LINE)
print(LINE)
