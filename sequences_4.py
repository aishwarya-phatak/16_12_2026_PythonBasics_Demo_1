#sequences
#5. tuples -- immutable
#generally used to store heterogenous data but can store homogenous data as well.
tuple_1 : tuple[int] = (1,2,3)                                  #homogenous data
tuple_2 : tuple = ("Bitcode", 89.90, 23, "Sneha")               #heterogenous data
tuple_3 : tuple = ("Sneha", "Karishma", "Prerna", "Mujaid")     #homogenous data

list_1 = ["java","Cpp","C","Kotlin","Swift","Swift UI"]

tuple_4 = tuple(list_1)
for i in tuple_4:
    print(i)

print("tuple 1 value at 0th index : ",tuple_1[0])
print("tuple 2 value at 3rd index : ",tuple_2[3])
print("tuple 3 value at 2nd index : ",tuple_3[2])