#lists

list_1 = [11,12,13,11,15]
for i in list_1:
    print(i)
print("--------------")
list_1.insert(1,89)
list_1.insert(2,44)
list_1.append(90)
print(list_1.count(11))

print("--------------")

for i in list_1:
    print(i)
print("--------------")

list_1.remove(90)
list_1.pop()
list_1.pop(3)

print("--------------")
for i in list_1:
    print(i)
    #print("+++")            #indentation defines scope of loop

print("------inserting another list--------")
list_2 = [33,55,66]
list_1.extend(list_2)

for i in list_1:
    print(i)

print("------Reverse--------")
list_1.reverse()

for i in list_1:
    print(i)
print("--------------")