#!/usr/bin/env python3
# Recommended: Python 3.6+

"""
Collatz Conjecture - Python

The Collatz conjecture, also known as the
3x + 1 problem, is a mathematical conjecture
concerning a certain sequence. This sequence
operates on any input number in such a way
that the output will always reach 1.

The Collatz conjecture is most famous for
harboring one of the unsolved problems in
mathematics: does the Collatz sequence really
reach 1 for all positive integers?

This program takes any input integer
and performs a Collatz sequence on them.
The expected behavior is that any number
inputted will always reach a 4-2-1 loop.

Do note that Python is limited in terms of
number size, so any enormous numbers may be
interpreted as infinity, and therefore
incalculable, by Python. This limitation
was only observed in CPython, so other
implementations may or may not differ.
"""

def collatz(number):
    if number % 2 == 0:
        return number // 2
    else:
        return 3 * number + 1

while True:
    print('Enter number (or type "exit" to quit):')
    user_input = input()

    if user_input.lower() == 'exit':
        break # Sai do loop se o usuário digitar 'exit'

    try:
        n = int(user_input)
    except ValueError:
        print('Error: Invalid argument. Please enter an integer.')
        continue # Volta para o início do loop para pedir outro número

    if n <= 0:
        print('Please enter a positive integer.')
        continue

    print(f'Collatz sequence for {n}:')
    while n != 1:
        n = collatz(n)
        print(n)

print("Programa encerrado. Até mais!")


