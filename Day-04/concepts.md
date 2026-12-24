
# Day 04 — Randomization and Lists

## 1. Randomization in Python

Python provides the `random` module to generate random values.

```python
import random
```

### random.randint(a, b)

Generates a random integer between two specified values, including both endpoints.

```python
random_integer = random.randint(1, 10)
print(random_integer)
```

### random.random()

Generates a random floating-point number greater than or equal to 0.0 and less than 1.0.

```python
random_number = random.random()
print(random_number)
```

You can multiply the result to scale the range.

```python
random_number = random.random() * 10
print(random_number)
```

### random.uniform(a, b)

Generates a random floating-point number within a specified range.

```python
random_float = random.uniform(1, 10)
print(random_float)
```

### Coin Toss Example

```python
random_heads_or_tails = random.randint(0, 1)

if random_heads_or_tails == 0:
    print("Heads")
else:
    print("Tails")
```

---

## 2. Python Lists

A list is an ordered and mutable collection of items.

Lists are created using square brackets `[]`.

```python
fruits = ["Cherry", "Apple", "Pear"]
```

A list can store multiple values in one variable.

### Accessing Items in Lists

Python uses zero-based indexing, meaning the first element has index 0.

```python
fruits = ["Cherry", "Apple", "Pear"]

print(fruits[0])  # Cherry
print(fruits[1])  # Apple
print(fruits[2])  # Pear
```

### Negative Indexing

Negative indexing allows you to access elements starting from the end of a list.

```python
fruits = ["Cherry", "Apple", "Pear"]

print(fruits[-1])  # Pear
print(fruits[-2])  # Apple
```

### Modifying List Items

Lists are mutable, meaning their elements can be changed after creation.

```python
fruits = ["Cherry", "Apple", "Pear"]

fruits[0] = "Orange"

print(fruits)
```

Output:

```text
['Orange', 'Apple', 'Pear']
```

### Adding Items with append()

The `append()` method adds a new element to the end of a list.

```python
fruits = ["Cherry", "Apple", "Pear"]

fruits.append("Orange")

print(fruits)
```

Output:

```text
['Cherry', 'Apple', 'Pear', 'Orange']
```

---

## 3. Random Selection from Lists

The `random.choice()` function selects a random element from a non-empty sequence.

```python
import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

print(random.choice(friends))
```

### Alternative: Random Indexing

You can also generate a random index and use it to access a list element.

```python
random_index = random.randint(0, 4)

print(friends[random_index])
```

**Important:** The maximum valid index of a list is its length minus one.

For a list containing five elements, valid indexes are 0 to 4.

---

## 4. Length of Lists and Strings

The built-in `len()` function returns the number of items in a list or the number of characters in a string.

### List Example

```python
fruits = ["Cherry", "Apple", "Pear"]

print(len(fruits))  # 3
```

### String Example

```python
name = "Shaheer"

print(len(name))  # 7
```

---

## 5. IndexError

An `IndexError` occurs when you attempt to access an index that does not exist in a list.

```python
fruits = ["Cherry", "Apple", "Pear"]

print(fruits[3])
```

This produces an `IndexError` because the valid indexes are 0, 1, and 2.

---

## 6. Nested Lists

A nested list is a list that contains other lists.

It can be useful for organizing related data into groups.

```python
fruits = ["Cherry", "Apple", "Pear"]

vegetables = ["Cucumber", "Kale", "Spinach"]

fruits_and_vegetables = [fruits, vegetables]

print(fruits_and_vegetables)
```

Output:

```text
[
    ['Cherry', 'Apple', 'Pear'],
    ['Cucumber', 'Kale', 'Spinach']
]
```

### Accessing Nested List Elements

You can use multiple indexes to access elements inside nested lists.

```python
print(fruits_and_vegetables[0][1])  # Apple

print(fruits_and_vegetables[1][2])  # Spinach
```

The first index selects the inner list, while the second index selects the element inside it.

---

## Key Takeaways

- The `random` module generates random values.
- `randint()` generates random integers.
- `random()` generates floating-point values between 0 and 1.
- `uniform()` generates random floating-point values within a range.
- Lists store multiple ordered elements.
- Python uses zero-based indexing.
- Negative indexing accesses elements from the end.
- Lists are mutable.
- `append()` adds elements to a list.
- `len()` returns the length of a list or string.
- Invalid indexes raise an `IndexError`.
- Nested lists organize data into multiple levels.
