def find_user(n):
    return "alice@example.com" if n == "alice" else None
try:
    email = find_user("bob")
    print(len(email))
except TypeError as e:
    print(f"Python : TypeError at runtime: {e}")
