def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) /len(numbers)

def median(numbers):
    if not numbers:
        return 0
    numbers_sorted = sorted(numbers)
    n = len(numbers_sorted)
    mid = n//2
    if n % 2 ==0:
        return (numbers_sorted[mid -1]+numbers_sorted[mid]) / 2
    return numbers_sorted[mid]