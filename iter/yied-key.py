def count_up_to(max_value):
    """A generator function that yields numbers from 1 up to max_value."""
    current = 1
    while current <= max_value:
        yield current  # Pauses the function and returns the current value
        current += 1   # Resumes right here on the next call


print("--- Using in a for loop ---")
for num in count_up_to(5):
    print(num)

print("\n--- Using manual next() ---")
counter = count_up_to(3)
print(next(counter))  # Output: 1
print(next(counter))  # Output: 2
print(next(counter))  # Output: 3
# Calling next(counter) again would raise StopIteration
