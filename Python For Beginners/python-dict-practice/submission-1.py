from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    my_count = {}
    for letter in word:
        if letter not in my_count:
            my_count[letter] = 1
        else:
            my_count[letter] += 1

    return my_count


# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
