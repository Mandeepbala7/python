"""
arr=[10,20,30,40,50,60,70,80,90]

#while loop
index=0
while(index<len(arr)):
    print(arr[index])
    index+=1
    
for loop
for i in arr:
    #print(i,i**2,sep="->")      #seperator
    #print(i,end=" ")             #end
    print(i)

for i in ["ram","sham","root","wood"]:
    print(i)
    
range:-it is a function which generates sequence of numeric objects.
range(stop)
range(start,stop)
range(start,stop,step)

for i in range(20):              ctrl+C for intrupting loop.     
    print(i)

for i in range(5,101,5):
    print(i)

for i in range(100,4,-5):
    print(i,end=" ")
"""
ele=[1,2,7,9,15,14]
num=int(input("enter the number to search :"))
for i in ele:
    if num==i:
        print("element found")
        break
else:
     print("element not found")


    
