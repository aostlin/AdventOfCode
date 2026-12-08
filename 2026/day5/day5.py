import math
from functools import partial
from itertools import product

def parse_input(file_path):
    with open(file_path, 'r') as file:
        line = file.readline()
    return line.split(' ')


def parse_func(button):

    def backspace(digit):
        if len(str(digit)) == 1:
            return 0
        return int(str(digit)[:-1])

    def multiply(a, b):
        return a * b

    def divide(a, b):
        return math.floor(a / b)

    def concat(a, b):
        if a == 0:
            return b
        return int(str(a) + str(b))

    def replacement(a, b, c):
        return int(str(a).replace(str(b), str(c)))

    def to_octal(a):
        return int(oct(a)[2:])

    if 'bksp' in button:
        return backspace

    if 'oct' in button:
        return to_octal

    if '/' in button:
        denom = int(button.split('/')[1][0])
        return partial(divide, b=denom)

    if '*' in button:
        factor = int(button.split('*')[1][0])
        return partial(multiply, b=factor)

    if '->' in button:
        old, new = int(button.split('->')[0][1]), int(button.split('->')[1][0]) 
        return partial(replacement, b=old, c=new)

    return partial(concat, b=int(button[1:2])) 


def create_func_lib(buttons):
    func_lib = {}
    for button in buttons:
        func_lib[button] = parse_func(button)
    return func_lib


def task2(func_lib):
    unique_vals = set()
    unique_vals.add(0)
    while True:
        new_vals = set()
        for display in unique_vals:
            for button in func_lib.keys():
                push = func_lib[button](display)
                if push <= 9999:
                    new_vals.add(push)
        if len(new_vals) == len(unique_vals):
            break
        unique_vals.update(new_vals)
    return unique_vals


if __name__ == "__main__":

    buttons = parse_input('./input.dat')

    func_lib = create_func_lib(buttons)

    unique_vals = set()
    for i in range(1,4):
        for button_comb in product(func_lib.keys(), repeat=i):
            display = 0
            for button in button_comb:
                display = func_lib[button](display)
                unique_vals.add(display)

    # Task 1
    print(sum(unique_vals))

    # Task 2
    print(sum(task2(func_lib)))