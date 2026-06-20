#TUPLE in python
'''tup =( 2,1,3,4,5)
print(len(tup))
print(tup[2])

tup=(1,)# tuple
print(tup)
print(type(tup))
# Tuple method
tup =( 2,1,3,4,5,1,2)
print(tup.count(5))# counting of number
print(tup.index(3))# indexing search of element


# Lets practice
# WAP to ask the user to enter names of their 3 favorites movies & store them in a list.
movies=[]
mov1= input("Enter first movies: ")
mov2= input("Enter second movies: ")
mov3= input("Enter third movies: ")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)

# WAP to check  if a list contain a palindrome of element.(hint:use copy()method)
# palindrome :- piche se aur samne se dono jagah se same ho (3,4,5,4,3)(ma'am)
list1=["m,m,m,m,m,m,m,m,m,"]
copy_list1= list1.copy()
copy_list1.reverse()
if(copy_list1==  list1):
		print("Palindrome")
else:
	print("NOT Palindrome")

#WAP to count the number of syudents with the "A" grade in the following tuple.
grade=("a","b","c","a","d","v","b","a")
print(grade.count("a"))'''


#Store the above values in alist & sort them from "A" to "D".
grade=["a","c","a","d","v","b","a"]
grade.sort()
print(grade)


























































