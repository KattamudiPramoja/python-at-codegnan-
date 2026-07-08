print("Strings intro")
#Accessing the string character by using inexing
#string_obj[index]
s="Codegnan"
print(s[0])
print(s[-1],s[-3],s[6])
#print(s[900])#IndexError: string index out of range

#string slicing
print("String Slicing")
print(s[:])
print(s[4:-1])
print(s[4:100])
print(s[:5])
print(s[:-5:-1])
print(s[::-1])
print(s[-1:-5:-1])
print(s[-2:-6])
print(s[-3::-1])
print(s[-100:100])
print(s[-2:2])
print(s[:4]+'z'+s[5:])
#type(obj):This function returns the print(type(s))

print("String Slicing")
print(s[:9])
print(s[2:5])

print("string concatenation")
p1="pramu"
p2="kattamudi"
print(p1+p2)


