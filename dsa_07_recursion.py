print("=" * 60)
print("DSA 07: Recursion - Functions Calling Themselves")
print("=" * 60)

# 1. Countdown
print("\n---- 1. Countdown ----")


def countdown(n):
    # Base case: stop when n reaches zero.
    if n == 0:
        print("Blast off!")
        return

    # Recursive case: print, then call the function with a smaller value.
    print(n)
    countdown(n - 1)


countdown(5)


# 2. Trace the recursive flow
print("\n---- 2. Understanding the Flow ----")


def countdown_with_trace(n, depth=0):
    indent = "  " * depth
    print(f"{indent}Entering countdown({n})")

    if n == 0:
        print(f"{indent}Base case reached")
        print(f"{indent}Leaving countdown(0)")
        return

    print(f"{indent}About to call countdown({n - 1})...")
    countdown_with_trace(n - 1, depth + 1)
    print(f"{indent}Finished with countdown({n})")


countdown_with_trace(3)


# 3. Factorial
print("\n" + "=" * 60)
print("Part 2: Practical Examples")
print("=" * 60)
print("\n---- 3. Factorial: n! = n * (n - 1) * ... * 1 ----")


def factorial(n):
    """Calculate n! using recursion."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 0
    return n * factorial(n - 1)


print(f"factorial(0) = {factorial(0)}")
print(f"factorial(1) = {factorial(1)}")
print(f"factorial(3) = {factorial(3)}")
print(f"factorial(5) = {factorial(5)}")


# 4. Sum a list
print("\n---- 4. Sum a List ----")


def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


print(f"recursive_sum([1, 2, 3, 4]) = {recursive_sum([1, 2, 3, 4])}")


# 5. Fibonacci
print("\n---- 5. Fibonacci ----")


def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


for number in range(8):
    print(f"fibonacci({number}) = {fibonacci(number)}")

    # 5. PRACTICAL EXAMPLE 3: Reverse a String
 # --------------------------
    print("\n--- 5. REVERSE A STRING ---")
    def reverse_text(text):
     """Reverse any string using recursion"""
     # ✅ BASE CASE: empty string or single character
     if len(text) <= 1:
         return text
     
     # 🌀 RECURSIVE CASE: last character + reverse the rest
     return text[-1] + reverse_text(text[:-1])
     print(f"'hello' reversed = '{reverse_text('hello')}'")
print(f"'Python' reversed = '{reverse_text('Python')}'")
 # --------------------------
 # 6. ⚠️ COMMON MISTAKES
 # --------------------------
print("\n--- 6. WHAT CAN GO WRONG ---")
print("❌ NO BASE CASE → Infinite Recursion = CRASH! 💥")
print("   Always make sure your recursion has a clear stopping point!\n")
print("✅ RULES FOR RECURSION:")
print("   1️⃣ Have a BASE CASE — know when to stop!")
print("   2️⃣ Each call should move CLOSER to the base case")
print("   3️⃣ Don't use it for everything — loops are often simpler & faster")
print("\n" + "=" * 60)
print("✅ RECURSION COMPLETE — Great Job!")
print("=" * 60)
