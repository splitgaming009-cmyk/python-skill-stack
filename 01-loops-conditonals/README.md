# 01 — Loops, Conditionals, Functions

## Task
Write a function `fizzbuzz_sum(n)` that returns the sum of all integers from 1 to n (inclusive) that are divisible by 3 or 5. Use a loop and conditionals. No `sum()`, no list comprehensions.

## Concepts tested
Variables, loops, conditionals, functions

## Program
```python
#function
def fizzbuzz_sum(n, x = 0) :
    #loop
    for i in range(1, n+1) :
        if i % 3 == 0 or i % 5 == 0 : #conditional
            x += i #sum/updation
    return x #return 

#use on user input
a = int(input("Enter : "))
print(fizzbuzz_sum(a))
```

## Example output
```
Enter : 5
8

[Program finished]
```

## Explanation
In this program we use a range() to get a list from 1 to n (the number user gave) and give each element to the variable i one by one and create a loop.

Inside the loop, there is a conditional (if-statement) that checks whether the number (i) is divisible by 3 or 5 (modulus gives the remainder so if it's perfectly divisible, it will give 0 and the value becomes true so the if statement can run).

This adds up into the number (i) to a pre defined variable x.

When the loop ends, the sum of all the numbers that passes the conditional i.e. stored in x are returned outside the function.

## Assessment
**Mark:** SOLID  
**Review:** Core loop and logic are correct, but exposing the accumulator x=0 as a default parameter is a design smell—make it a local variable inside the function. (Also, in Python 3 range() returns a lazy range object, not a list.)

## End