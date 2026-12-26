from collections import Counter

def count_elements_in_tuples(list_of_tuples):
    TotalValue = Counter()
    for items in list_of_tuples:
        for element in items:
            TotalValue[element] += 1
    return dict(TotalValue)

LIST_OF_INTEGERS = [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
print(count_elements_in_tuples(LIST_OF_INTEGERS))