def average(nums: list[float]) -> float:
    """Return the average of the values in nums."""
    if not nums:
        raise ValueError("There are no numbers to average.")
    return sum(nums) / len(nums)
    # total = 0
    # for num in nums:
    #   total += num
    # return total / len(nums)


result: float = average([1, 7, 3, 4, 10, 17, 23, 40])
result2: float = average([1, -1])
# result3: float = average([])
print(f"The average is {result}")
print(f"The average is {result2}")
# print(f"The average is {result3}")

# def percentage(part: float, whole: float) -> float:
#   """Return what percentage 'part' is of 'whole'."""
#   if whole == 0:
#     raise ValueError("Whole cannot be 0")
#   return part / whole * 100

# result2: float = percentage(5, 50)
# print(f"The percentage is {result2}%")
