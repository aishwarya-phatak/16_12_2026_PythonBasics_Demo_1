# 3. sequences
# str -- immutable
name = "Aishwarya"

organization = 'Bitcode'
print("\n name : ", name, "\n organization : ", organization)

address = """
Bitcode Technologies,
Bhosale House,
Erandawne,
Karve Road,
Pune 4.
"""
print(address)

#str slicing
print(name[0])          #ltr --> 0th index is the start
print(name[6])
print(name[2:5])
print(name[-1])         #rto --> -1 index is the start
print(name[:6])
print(name[0:9:2])
print(name[-4 : -1])
print(name[-1 : -10 : -1])

print("\n---------------\n")
#functions called on str
print(name.lower())
print(name.upper())
print(name.count("a"))          #number of occurrences of a
print(name.find("s"))           #position/index of 's'
print(name.title())


# name1 = "Utkarsh"
# print(name1[0:4])
# print(name1[0:7:2])
# print(name1[::2])
# print(name1[-4:-1])