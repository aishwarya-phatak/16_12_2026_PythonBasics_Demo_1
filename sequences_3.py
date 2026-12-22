#lists
#iteration
list_one : list = [10,12,4,13,90]

for i in list_one:
    print(i)

print("--------------")
list_one.append(45)
for eachNumber in list_one:
    print(eachNumber)

print("--------------")

list_one.pop()
for eachNumber in list_one:
    print(eachNumber)

print("--------------")
list_one.pop(4)
for eachNumber in list_one:
    print(eachNumber)

print("--------------")

for eachNumber in list_one:
    print(eachNumber)

print("--------------")
list_one.remove(13)

for eachNumber in list_one:
    print(eachNumber)

print("--------------")
list_one.extend([3,90,71])

for eachNumber in list_one:
    print(eachNumber)

print("--------------")


list_one.reverse()

for eachNumber in list_one:
    print(eachNumber)

print("--------------")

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