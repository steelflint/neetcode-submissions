def add_two_numbers() -> int:
    numbers_with_commas = input()
    comma_delete = list(numbers_with_commas.split(","))
    after = []
    for number in comma_delete:
        after.append(int(number))
    sum = 0 
    for nums in after:
        sum += nums
    return sum
        



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
