import math

def share(n):
    return math.ceil(n/7)

print(share(15))

def share2(n):
    for x in range(1, 100):
        if (x * 6) % n == 0:
            return x

print(share2(6))

def share3(slice, n):
    for x in range(1, 100):
        if x * slice >= n:
            return x
    
print(share3(4, 12))

def avg(numbers):
    result = 0
    for number in numbers:
        result += number
    return result / len(numbers)

print(avg([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(avg([89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]))