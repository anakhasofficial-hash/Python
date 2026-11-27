# define a function which accept the list of numbers and return the two numbers their sum equals to the target given index of numbers

num = [2,4,3,6,8]

target = 6

lis = []

def two_num_sum(nums):

    for i in range(len(num)):

        for j in range(i+1,len(num)):

            if num[i] + num[j] == target:

                lis.append(i)

                lis.append(j)

    print(lis)

two_num_sum(num)
