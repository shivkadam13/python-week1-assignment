"""Five list-operation challenges."""


def largest_and_smallest(numbers):
    return max(numbers), min(numbers)


def remove_duplicates(numbers):
    unique = []
    for number in numbers:
        if number not in unique:
            unique.append(number)
    return unique


def sort_without_builtin(numbers):
    result = numbers[:]
    for index in range(len(result)):
        for next_index in range(len(result) - 1 - index):
            if result[next_index] > result[next_index + 1]:
                result[next_index], result[next_index + 1] = result[next_index + 1], result[next_index]
    return result


def common_elements(first, second):
    return [item for item in first if item in second]


def count_even_and_odd(numbers):
    even = sum(number % 2 == 0 for number in numbers)
    return even, len(numbers) - even


if __name__ == "__main__":
    values = [4, 7, 2, 7, 9, 2]
    print("Largest and smallest:", largest_and_smallest(values))
    print("Without duplicates:", remove_duplicates(values))
    print("Sorted:", sort_without_builtin(values))
    print("Common elements:", common_elements(values, [2, 5, 7, 10]))
    print("Even and odd:", count_even_and_odd(values))
