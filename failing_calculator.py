def average_ratios(numbers):
    total = 0
    for i in range(len(numbers)):
        # BUG: Crashes on zero
        total += 100 / numbers[i] 
    return total / len(numbers)

print(average_ratios([10, 5, 0]))
def average_ratios(numbers):
    if not numbers:
        raise ValueError("numbers list cannot be empty")

    total = 0.0
    count = 0
    for n in numbers:
        if n == 0:
            continue  # veya raise ZeroDivisionError("zero value in numbers")
        total += 100 / n
        count += 1

    if count == 0:
        raise ValueError("numbers contains no non-zero elements")

    return total / count


if __name__ == "__main__":
    print(average_ratios([10, 5, 0]))