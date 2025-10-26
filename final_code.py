Certainly! To compute Fibonacci numbers efficiently, we can use either memoization with recursion or an iterative approach. Below, I'll provide both implementations.

### 1. Memoization Approach

In this approach, we use a dictionary to store previously computed Fibonacci numbers, which helps avoid redundant calculations.

```python
def fibonacci_memoization(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]

# Example usage
n = 10
print(f"Fibonacci number at position {n} (using memoization): {fibonacci_memoization(n)}")
```

### 2. Iterative Approach

This approach uses a simple loop to compute Fibonacci numbers, which is efficient and has a linear time complexity.

```python
def fibonacci_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Example usage
n = 10
print(f"Fibonacci number at position {n} (using iterative approach): {fibonacci_iterative(n)}")
```

### Summary

Both methods are efficient compared to the naive recursive approach. The memoization method is useful when you want to maintain the recursive structure, while the iterative method is straightforward and often preferred for its simplicity and efficiency. You can choose either based on your preference or specific use case.