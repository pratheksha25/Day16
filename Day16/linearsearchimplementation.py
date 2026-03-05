'''
lis = list(map(int,input().split()))
target = int(input())
print(lis,target)
for ele in lis:
    if ele == target:
        print("Element Found")
        exit(0)
print("Hi")   # it will not execute due to exit(0)
'''

def linearSearch(elements,target):
  for ele in elements:
    if ele == target:
        return "Element Found" # return statement deactivate the exit(0)    
        exit(0)
lis = [2,3,8,20,35,67,56]
print(linearSearch(lis,56))
print(linearSearch(lis,5))