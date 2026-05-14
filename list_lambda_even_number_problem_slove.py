# There is a list:
#
# numbers = [12, 5, 7, 20, 33, 18, 9]
#
# Tasks:
#
# Filter only the even numbers using a lambda function.
#
# Find the square of all those even numbers.
#
# Print the new list.
#
# Print the total sum of the new list.

number=[12,5,7,20,33,18,9]
lm=list(filter(lambda z:z%2==0,number))
l=list(map(lambda x:x**2,lm))
print("even number list is : ",l)
sum=0
for i in range(len(l)) :

    sum=sum+l[i]
print("total is : ",sum)





