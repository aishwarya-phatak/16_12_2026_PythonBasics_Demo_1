#bytes & bytearray

#way 1 - creating empty bytes of size 5
barr = bytes(5)

#way 2
elements = [12,10,23,45]
arr_1  = bytes(elements)
for i in arr_1:
    print(i)

#way 3 - stores ASCII values
barr2 = b"ABC"
for i in barr2:
    print(i)

#bytearray
arr_2 = [1,2,3,4,5]

byte_arr_3 = bytearray(arr_2)
for i in byte_arr_3:
    print(i)

byte_arr_3.append(56)
byte_arr_3.insert(1,88)
print("------------")
for i in byte_arr_3:
    print(i)

for i in range(1,6):
    print(i)