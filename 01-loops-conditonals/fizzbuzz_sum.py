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