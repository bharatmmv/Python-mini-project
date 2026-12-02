num=[1,2,4,5,7,3]

largest=0
second_largest=0
n=len(num)
for i in range(n):
    if num[i]<largest:
        largest=second_largest
        num[i]=largest

print(largest)
print(second_largest)