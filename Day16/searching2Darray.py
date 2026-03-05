def linearSearch(elements,target):
  for i in elements:
    for j in elements:
        if elements[i][j] == target:
            return "Element Found" # return statement deactivate the exit(0)    
        
lis = [[2,3,8],[20,35,5],[1,67,56]]
print(linearSearch(lis,56))
print(linearSearch(lis,5))