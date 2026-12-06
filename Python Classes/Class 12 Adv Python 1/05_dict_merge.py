from typing import Dict


dict_1 : Dict[str , int] = {
    "a" : 1,
    "b" : 2
}
dict_2 : Dict[str , int] = {
    "c" : 3,
    "d" : 4
}

merge = dict_1 | dict_2

print(merge)