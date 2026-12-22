#sets
#set
#unordered collection which filters unique elements
set_1 = {11,22,33,44,11,23,89}
set_2 = {97,45,36,18,11,97,36}

#uncommon elements are taken out
set_5 = {1,2,3,4}
set_6 = {3,4,5,6}
print("\n----difference----\n")
print(set_6.difference(set_5))  #produces different output - depends on which set object method is called upon
print(set_5.difference(set_6))

print(set_1)
print(set_2)

print("\n------add an element to the set------\n")
set_1.add(55)
print(set_1)
print("\n------intersection of sets------\n")       #common elements
print(set_1.intersection(set_2))
print(set_2.intersection(set_1))
print("\n------union of sets------\n")              #both common and uncommon elements
print(set_1.union(set_2))
print(set_2.union(set_1))
print("\n-------length of set------\n")
print("Length of set 1 : ",len(set_1))
print("Length of set 2 : ",len(set_2))


list_1 = [90,2,89,76]
set_1.update(list_1)
print(set_1)

#frozen set -- immutable
set_3 = frozenset({12,13,14,12,12,15})
print(set_3)
print("\n--------difference between two sets---------\n")
print(set_3.difference(set_2))