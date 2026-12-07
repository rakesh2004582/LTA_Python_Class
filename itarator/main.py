# Part 1: Using Python's built-in iterator
print("--- Built-in Iterator ---")
fruits = ["apple", "banana", "cherry"]
fruit_iterator = iter(fruits)  # Get an iterator from the list

print(next(fruit_iterator))  # Output: apple
print(next(fruit_iterator))  # Output: banana
print(next(fruit_iterator))  # Output: cherry
# Calling next() again would raise a StopIteration error


# Part 2: Creating a Custom Iterator
class CountUpTo:
    """A custom iterator that counts from 1 up to a given max number."""
    
    def __init__(self, max_value):
        self.max_value = max_value
        self.current = 1

    def __iter__(self):
        # Returns the iterator object itself
        return self

    def __next__(self):
        # Returns the next value or stops the iteration
        if self.current <= self.max_value:
            number = self.current
            self.current += 1
            return number
        else:
            # Signals to Python that there are no more items
            raise StopIteration


print("\n--- Custom Iterator (for loop) ---")
counter = CountUpTo(5)
for num in counter:
    print(num)

print("\n--- Custom Iterator (manual next) ---")
manual_counter = CountUpTo(3)
print(next(manual_counter))  # Output: 1
print(next(manual_counter))  # Output: 2
print(next(manual_counter))  # Output: 3
