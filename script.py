string = str(input("Enter your own string: "))

string2 = ''
for i in string:
    string2 = i + string2

print("\n Oringinal string: " , string)
print("\n Reversed string: " , string2)