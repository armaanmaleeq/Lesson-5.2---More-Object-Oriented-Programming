fruits = ['apple', 'banana', 'cherry', 'mango', 'watermelon']

print()
for index, fruit in enumerate(fruits):
    print(f"Fruit at index {index}: {fruit}")

print("\n--- Starting index from 10 ---")

for index, fruit in enumerate(fruits, start = 10):
    print(f"Fruit number {index}: {fruit}")

print()