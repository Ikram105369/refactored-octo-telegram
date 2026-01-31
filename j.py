num = int(input("Enter a number00: "), 2)

if num & 1:
    print("Circuit is ON")
else:
    print("Circuit is OFF")

num = num ^ (1 << 1)
print("New circuit state (binary):", bin(num)[2:])
