def binarysearch(lis,target):
    low=0
    high=len(lis)-1
    while low <= high:
        mid=(low+high)//2
        if lis[mid]==target:
            return "element found"
        elif lis[mid]<target:
            low=mid+1
        else:
            high=mid-1
        return "element not found"
elements=[1,2,3,4,5,6]
target=8
print(binarysearch(elements,target))