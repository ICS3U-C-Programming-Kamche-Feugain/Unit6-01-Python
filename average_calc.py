#!/usr/bin/env python3\
# Created By:Kamche
# Created on: December 14, 2026
# This program generates random numbers
# between 1 and 100
# using arrays
import random

import constants


def main():

    # Create an empty list
    list_of_int = []

    # Generate 10 randoms numbers
    for i in range(constants.MAX_ARRAY_SIZE):
        number = random.randint(constants.MIN_NUM + 1, constants.MAX_NUM)
        list_of_int.append(number)

        # Display the generated number
        print("The random number is : ", list_of_int[i])

    # calculate the average
    total = 0

    for i in range(constants.MAX_ARRAY_SIZE):
        total = list_of_int[i] + total

    average = total / constants.MAX_ARRAY_SIZE

    # Display the average
    print("The average is: {} ".format(average))


if __name__ == "__main__":
    main()
