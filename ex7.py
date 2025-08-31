#################################################################
# FILE : ex7.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs ex7 2025
# DESCRIPTION: in this exercise we solve problems by exclusively using
# recursion and helper functions provided by ex7_helper
# WEB PAGES I USED: https://en.wikipedia.org/wiki/Tower_of_Hanoi
#################################################################


from ex7_helper import add, subtract_1, is_odd, divide_by_2, append_to_end


# Part A - task 1
# in this task the mult function multiplies x by y with the help of recursion
# also by only using imported helpers add and subtract_1 from ex7_helper


def mult(x, y: int):

    if y == 0:
        return 0

    return add(x, mult(x, subtract_1(y)))

# Part A - task 2
# in this task the is_even function returns True if x is even
# and False if it is odd with the help of subtraction by 1 helper


def is_even(x: int):

    if x == 0:
        return True #even

    elif x == 1:
        return False #odd

    # keeping on subtracting 2 until we get to 1 or 0
    return is_even(subtract_1(subtract_1(x))) #



# Part A - task 3
# in this task the function log_mult multiplies in log time
# with the help of addition, is_odd and division by 2 helpers

def log_mult(x, y: int):
    if y == 0:
        return 0

    if is_odd(y):
        return add(x, log_mult(add(x, x), divide_by_2(y)))

    else:
        return log_mult(add(x, x), divide_by_2(y))


#part A - task 4

#this function does base**exponent using recursion by only using
# the helpers and also a previous function log_mult


def fast_power(base: int, exp: int):
    if exp == 0:
        return 1

    if exp == 1:
        return base

    half = fast_power(base, divide_by_2(exp))
    square = log_mult(half, half) # using task 3

    if is_odd(exp):
        return log_mult(square, base)

    return square


# this is the main function of the task that checks if
# a non-negative integer can be made by multiplying the same number
# by itself b times using recursion


def is_power(b: int, x:int):
    if x < 0:
        return False

    if b == 0:
        return x == 1

    if b == 1:
        return x >= 0

    if x == 0:
        return True  #this way n = 0 works for b>0

    if x == 1:
        return True # n = 1 for b>0


    #an inner function that searches for n (n ** b == x)
    #and returns a boolean value
    def search_n(low: int, high: int):
        if low > high:
            return False

        mid = divide_by_2(add(low, high)) #the same as (low+high) //2
        mid_power = fast_power(mid, b)

        if mid_power == x:
            return True

        elif mid_power < x:
            return search_n(add(mid, 1), high)

        else:
            return search_n(low, subtract_1(mid))

    return search_n(0, x)

# Part A - task 5
# in this task the function reverses a string using helpers append_to_end


def reverse(s: str, i: int = 0) -> str:
    if i == len(s): # if the string is empty
        return ''

    return append_to_end(reverse(s, i + 1), s[i])



# Part B - task 6
# in this task the function solves the hanoi game ny recursively
# moving n  number of discs from the initial tower to the final tower

def play_hanoi(hanoi: any, n: int, src: any, dest: any, temp: any):
    if n <= 0:
        return None

    #moving top n-1 from the initial tower to the final one while dest is spare
    play_hanoi(hanoi, n - 1, src, temp, dest)

    #moving the largest disc from src to dest
    hanoi.move(src, dest)

    #moving n-1 from temp to dest while src is spare
    play_hanoi(hanoi, n - 1, temp, dest, src)


# Part B - task 7
# in this task the function  counts how many times digit 1 appears
# from 1 to num whilst using arithmetics and recursion

# this function counts how many times 1 appears within a single number
def count_of_ones_number(num: int) -> int:
    if num == 0:
        return 0

    last_digit_is_one = 0
    # working with decimal numbers
    if num % 10 == 1:
        last_digit_is_one = 1

    return last_digit_is_one + count_of_ones_number(num // 10)

# the main function that counts how many times 1 appears from 1 to num
def number_of_ones(num: int) -> int:
    if num <= 0:
        return 0

    return number_of_ones(num - 1) + count_of_ones_number(num)


# Part B - task 8
# in this task the function checks whether 2D lists of integers are equal

# first we will compare flat lists
def compare_1d_lists(row1, row2, i=0):
    if len(row1) != len(row2):
        return False

    if i == len(row1):  #all matched
        return True

    if row1[i] != row2[i]:
        return False

    return compare_1d_lists(row1, row2, i + 1)

# now comparing 2d lists

def compare_2d_lists(list1, list2, i=0):

    if len(list1) != len(list2):
        return False

    if i == len(list1): # comparing all the rows
        return True

    if not compare_1d_lists(list1[i], list2[i]):
        return False

    return compare_2d_lists(list1, list2, i + 1)



# Part B - task 9
# in this task the function builds a list where each element is a deep copy
# of previous elements

def deep_copy_list(lst, i = 0):
    if i == len(lst):
        return []

    copied_rest = deep_copy_list(lst, i + 1)
    copied_inner_list = deep_copy_list(lst[i])
    copied_rest.append(copied_inner_list)

    return copied_rest


def magic_list(n: int):
    if n == 0:
        return []

    smaller_magic_list = magic_list(n - 1)
    smaller_magic_list.append(deep_copy_list(smaller_magic_list))
    return smaller_magic_list



