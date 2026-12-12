

def calculate(number):
    total = 1 

    for num in number:
        total += num

    return total

sales = [100, 200, 300, 400]

result = calculate(sales)

print("Total sales:", result)

