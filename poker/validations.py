
def str_to_int(n):
    try:
        return int(n)
    except:
        return int(10)


def get_index_cards():
    list_nums = "4 4 4 4"
    while len(list_nums.split()) > 3 or len(set(list_nums.split())) != len(list_nums.split()):
        list_nums = input("Replace up to 3 cards (Enter to keep all) > ")
        list_nums_sort = sorted(list_nums.split())
        for n in list_nums_sort:
            n = str_to_int(n)
            if n < 0 or n > 4:
                list_nums = "1 1 1"
    return list_nums_sort
    
