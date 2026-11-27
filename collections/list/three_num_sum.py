num = [2,4,3,6,8,1,5,7,9]

target = 9

lis = []

def three_num_sum(nums):

    for i in range(len(num)):

        for j in range(i+1,len(num)):

            for k in range(j+1,len(num)):

                if num[i] + num[j] + num[k] == target:

                    lis.append([i,j,k])

    print(lis)

three_num_sum(num)
