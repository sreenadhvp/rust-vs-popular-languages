# Python: bounds-checked at runtime -> IndexError.
username = b"alice\0\0\0"
print("Python : ", end="")
try:
    for i in range(24):
        ch = username[i]
        print(chr(ch) if ch else ".", end="")
except IndexError:
    print("   <- IndexError at index 8, nothing leaked")
