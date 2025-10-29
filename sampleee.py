'''def update(x):
    x=8
    print("x",x)

a=10
update(a)
print("a",a)'''
import numpy as np

'''#Function to Add Two Numbers:


def add_num(num1,num2):
    res=num1+num2
    print("Sum",res)

add_num(3,3)'''


#We return a value from the function using the return statement.
'''
def function_statement(num):
     c=num*num
     return c

res=function_statement(5)
print("res",res)'''

'''import numpy as np
import time

start=time.time()

a=np.arange(1000)
b=np.arange(2222,3333)


print(time.time()-start)'''

'''
'''



'''
import numpy as np

arr1=np.array([1,1,1])

res=arr1+4

print(res)'''

'''import numpy as np

arr1=np.array([2,2,2])
arr2=np.array([[2],[2],[2]])

res=arr1+1
res2=arr2+1
s=res+res2
print(s)'''


'''import numpy as np

arr1=np.array([[1,2,3],[2,2,2]])
print(arr1.ndim)
arr2=np.array([3,3,3])
print(arr2.ndim)
res=arr1+arr2
print(res)'''

'''import numpy as np

arr1=np.array([[1,2],[2,2],[2,2]])
arr2=np.array([3,3,3])

res=arr1+arr2
print(res)'''

'''import numpy as np
from numpy.random import Generator as gen
from numpy.random import PCG64 as pcg




arr_rg=gen(pcg(seed=101))
print(arr_rg)
print(arr_rg.normal(size=(5,5)))'''


#1D array:


'''import numpy as np

arr1=np.array([1,1,1])
print(arr1)'''

#2D Array :

'''import numpy as np

arr1=np.array([[1,1,1],[1,1,1]])
print(arr1)'''

# Zeros Filled Array:

'''import numpy as np

arr1 =np.zeros([2,2],dtype=bool)
print(arr1)
# ones
n4=np.ones([2,2],dtype=bool)
print(n4)'''

'''import numpy as np'''


'''arr=np.ones([4,2,3],dtype=int)
print(arr)

ars=np.empty([4,4])
print(ars)


range=np.arange(10)
print(range)
lin=np.linspace(0,20,num=5,dtype=int)
print(lin)
'''








'''import numpy as np

arr1 =np.array(42)
print(arr1)



arr1=np.array([1,2,3,4])
print(arr1)


arr1=np.array([[1,2,3],[2,3,3]])
print(arr1)


arr1=np.zeros([1,2],dtype=int)
print(arr1)


arr1=np.ones([1,2],dtype=int)
print(arr1)

arr1=np.empty([5,2])
print(arr1)

arr1=np.arange(1,11)
print(arr1)

'''


'''
import numpy as np

a=np.array(42)
b=np.array([1,2,3])
c=np.array([[1,2,3],[1,2,4]])
sb=np.array([[[1,2,3],[1,2,3],[3,6.8,7]]])


print(a.ndim,b.ndim,c.ndim,sb.ndim)
'''






'''import numpy as np

arr=np.array([1,2,3],ndmin=3)

print(arr)
print(arr.ndim)'''



#Access array Elements:

#Get the first element from the following array:


'''import numpy as np

arr=np.array([1,2,3])
print(arr[0])

#o/p =1'''

#Get the second element from the following array.


'''import numpy as np #alias for references

arr=np.array([1,2,3])
print(arr[1])'''




#Get third and fourth elements from the following array and add them:

'''import numpy as np

arr=np.array([1,2,3,4])
print("value : ", arr[2]+arr[3])'''



'''import numpy as np

arr=np.linspace(1,2,num=3)
print(arr)
'''

'''
import numpy as np

arr=np.full([2,3],99)
print(arr)

arr=np.empty([2,3])
print(arr)

print(arr.fill(9))
'''


#Creating the Arrays

import numpy as np

arr=np.ones([2,3,3],dtype=int)
print(arr)





















