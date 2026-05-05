def calculate_sum(numbers):
    total=0
    for num in numbers:
        total += num
    return total
my_list=[]
n=int(input("enter the number of elements in the list:"))
for i in range(n):
    num=float(input("enter element {}:".format(i+1)))
    my_list.append(num)
result=calculate_sum(my_list)
print("the sum of the list is",result)
