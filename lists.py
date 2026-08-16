mylist = [] 
n = int(input("Enter number of elements: ")) 
print("Enter list elements:") 
for i in range(0, n): 
    e = input() 
    mylist.append(e) 
print("List elements:", mylist) 
print("Fourth element of the list:", mylist[3]) 
print("Element from 3rd to last:", mylist[2:]) 
n = input("Enter new element to be inserted: ") 
mylist.insert(3, n) 
print("List elements:", mylist) 
print("Length of list:", len(mylist)) 
list2 = [8, 9, 4] 
mylist = mylist + list2 
print("Content of list:", mylist) 
print("Length of list:", len(mylist)) 