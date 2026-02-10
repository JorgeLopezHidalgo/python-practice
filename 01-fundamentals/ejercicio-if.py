#!/bin/python3

import math
import os
import random
import re
import sys


# def number(n):
#     if n >= 1 and n <= 100:
#         if n % 2 == 0 and n <= 20:
#             if n > 1 or n < 6:
#                 print("Not Weird")

#             elif n > 6 or n <= 20:
#                 print("Weird")

#             else:
#                 print("Weird")

#         elif n % 2 == 1 and n <= 20:
#             print("Weird")

#         else:
#             print("Not Weird")
#     else:
#         print("You are out of range")

n = int(input())
list = []

for i in range(1, n + 1):
    list.append(i)

resultado = (str(x) for x in list)
print("".join(resultado))
0