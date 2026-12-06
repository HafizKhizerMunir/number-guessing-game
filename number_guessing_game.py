# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 20:48:16 2026

@author: hafiz
"""

import math

range_of_user = int(input("Enter your range in which you want to play: "))


def guess_number(lst):
    global range_of_user

    max_tries = math.floor(math.log2(range_of_user + 1)) + 1

    print("---------Guessing Game---------")
    print(f"We can guess your number in max {max_tries} tries: ")

    start = 0
    count = 0
    end = len(lst) - 1

    while start <= end:
        count += 1
        mid = (start + end) // 2

        idea_target = input(
            f"Is {lst[mid]} your required number (YES/NO): "
        )
        idea_target = idea_target.upper()

        if idea_target == "YES":
            print(f"Found in {count} count")
            return

        elif (idea_target=="NO"):
            greater = input(
                f"Is your number greater than {lst[mid]} (YES/NO): "
            )
            greater = greater.upper()

            if greater == "YES":  # Number of user is greater
                start = mid + 1
            elif (greater=="NO"):
                end = mid - 1
            else:
                 print("-------- Invalid input --------")
                 break
        else:
            print("-------- Invalid input --------")
            break
    print(f"Not in first {range_of_user} numbers")


lst = [i for i in range(range_of_user + 1)]

guess_number(lst)
