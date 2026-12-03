from typing import List

def read_integers() -> List[int]:
    numbers = input()
    newlist = []

    number_list = list(numbers.split(","))
    for number in number_list:
        newlist.append(int(number))
    return newlist





# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
