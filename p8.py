#Dicitionary
'''info ={
"key" :"value",
"name" :"ananya kushwaha",
"learning" :"python",
"age" :17,
"marks":91.5,
"topic":("dict","set"),
"subject":["python","c","java","javascript"],
"is_adult":True,
24102008:24012007
}
null_dict={}
null_dict["name"]="anushka kushwaha"
print(null_dict)
print(info)
print(type(info))
print(info["topic"])
info["name"]="Anushka" # change the name
print(info)'''

# nested dictionary
'''sstudent={
"name":"Ananya kushwaha ",
"subject": {
"phy":62,
"che":82,
"maths":63
}
}
print(student["subject"])
print(student["subject"]["phy"])

# Dictionary Methods
print(student.keys())
print(list(student.keys()))

print(len(student))# lenght of keys
print(student.values()
print(list(student.values()))

print(student.items)
print(list(student.items()))
pairs =list(student.items())

print(pairs[0])
print(pairs[1])

#print(student("name2")) #error
print(student.get("name2"))

student.update({"city":"delhi"})# update
print(student)#or same dono update statement

new_dict={"city":"delhi"}
student.update(new_dict)
print(student)'''

#SET in Python
'''collection={1,2,3,3,"hello","hello","World"} #unique and immutable(jo change nahi hoti hai)
print(collection)
print(type(collection))
print(len(collection))
collection1 = {} #dictionary
collection2 = set() #empty set; syntax
print(collection1)
print(type(collection2))

# set methods
collection=set()
collection.add(1)
collection.add(2)
collection.add("ananyakush")
collection.add((1,2,3))
# collection.clear() # khali karne ke lia use karte hai
print(collection)
print(len(collection))


collection={"hello","apnacollege","world","coding","python"}
print(collection.pop())# arandom values
print(collection.pop())

set1={1,2,3,4}
set2={2,3,4,5}
print(set.union(set1,set2))     #{1,2,3,4,5}
print(set.intersection(set1,set2))    #{2,3,4}


# store following word meaning in python dictionary
dict={
"Cat":"A small animal",
"Table":["a piece of furniture","list of facts & figures"]
}
print(dict)

# You are given  of subjects.Asume one classroom is required for 1 subject.How
 # many classroom are needed by all students.
subject = {
"python","java","c++","python","javascript","java","python","java","C++","c"
}
print(subject)
print(len(subject))
 

#WAP to enter marks of 3 subjects from the user and store them in a dictionary .Start with an empty & add one by one .Use subject namw as key & marks as value.

marks={}
x=int(input("Enter phy: "))
marks.update({"phy":x})

x=int(input("Enter chem: "))
marks.update({"chem":x})

x=int(input("Enter math: "))
marks.update({"math":x})

print(marks)'''


#Figure out a way to store 9 & 9.0 asseparate values in the set.(you can take help of built -in data types)
values={9,"9.0"}
print(values)

values={
("float",9.0),
("int",9)
}
print(values)
























