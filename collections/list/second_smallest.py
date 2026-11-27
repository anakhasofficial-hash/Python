numbers = [5,2,8,7,9,3]

smallest = float("inf")     # positive infinity      1000000000000000 > float("inf")    # false

sec_smallest = float("inf")

for i in numbers:

    if i < smallest:

        sec_smallest = smallest

        smallest = i

    elif i > smallest and i < sec_smallest:

        sec_smallest = i

print(smallest,sec_smallest)