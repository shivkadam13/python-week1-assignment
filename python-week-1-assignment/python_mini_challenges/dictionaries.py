"""Five dictionary-based challenges."""


def character_frequency(text):
    frequency = {}
    for character in text:
        frequency[character] = frequency.get(character, 0) + 1
    return frequency


def merge_dictionaries(first, second):
    return {**first, **second}


def key_with_maximum_value(data):
    return max(data, key=data.get)


def average_marks(student_marks):
    return sum(student_marks.values()) / len(student_marks) if student_marks else 0


def group_by_category(items):
    grouped = {}
    for name, category in items.items():
        grouped.setdefault(category, []).append(name)
    return grouped


if __name__ == "__main__":
    marks = {"Aarav": 84, "Diya": 92, "Kabir": 76}
    print("Character frequency:", character_frequency("banana"))
    print("Merged dictionaries:", merge_dictionaries({"a": 1}, {"b": 2}))
    print("Highest marks:", key_with_maximum_value(marks))
    print("Average marks:", average_marks(marks))
    print("Groups:", group_by_category({"Pen": "Stationery", "Milk": "Grocery", "Pencil": "Stationery"}))
