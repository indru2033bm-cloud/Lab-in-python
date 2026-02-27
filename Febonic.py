n = int(input("Enter a number: "))
first = 0
sec = 1
print(first)
print(sec)
while(sec <= n):
    thir = first + sec
    first = sec
    sec = thir
    print(thir)