#mappings
#dictionary - mutable, unordered collection of elements

dict_1 : dict[int,str] = {1 : "Sneha" , 2 : "Prerna", 3 : "Karishma"}
print(dict_1)
for k, v in dict_1.items():
    print(k,v)
print("++++")
dict_1.pop(3)
dict_1.popitem()
dict_1.update({4 : "Mujaid"})

for k, v in dict_1.items():
    print(k,v)

print("\n==============\n")
dict_3 = dict({65 : "A",
                      66 : "B" ,
                      67 : "C"})
print(dict_3)

for k,v in dict_3.items():
    print(k,v)

print("\n==============\n")
student_dictionary = dict({"name" : "Snehal",
                                           "aadhar_card" : 25254646,
                                           "blood_group" : "A+" ,
                                           "weight" : 75,
                                           "height" : 5.6})
print(student_dictionary)
print("\n------------items include both------------\n")
for k,v in student_dictionary.items():
    print(k,v)

print("\n------------keys------------\n")
for key in student_dictionary.keys():
    print(key)

print("\n------------values------------\n")
for value in student_dictionary.values():
    print(value)