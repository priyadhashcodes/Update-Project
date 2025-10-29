'''#wap to print number 1 to 5

count=0
while count<=5:
    print(count)
    count=count+1'''


'''#wap to print number 5 to 1:


count=5

while count>=1:
    print(count)
    count=count-1'''
'''

#wap to print 1 to 10 even:


count=1
while count<=10:
    if count%2==0:
        print(count)
    count+=1'''

'''count =1
while count<=10:
    if count%3==0:
        print(count)
    count+=1'''

import numpy as np


arr1=np.array([1,2,3])

print(arr1)

arr=np.zeros([2,2,3],dtype=int)
print(arr)



arr=np.ones([2,2],dtype=int)
print(arr)


arr=np.empty([2,2])
print(arr)


arr=np.full([2,2],99)
print(arr)

print(arr.ndim)
print(arr.shape)

arr=np.zeros([1,2,3],dtype=int)
print(arr)

print(arr.shape)
print(arr.ndim)


print(arr.shape)
print(arr.size)
print(arr.dtype)

print(arr.itemsize)
print(arr.nbytes)



print(arr.size*arr.itemsize)


arr=np.array([1,3,6,5])
arr=np.sort(arr)


arr1=np.array([[6,2,7],[5,10,1]])



print(np.transpose(arr1))









