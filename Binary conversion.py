#Input a decimal number
num = int(input("Enter a decimal number: "))
t = num
binary = ""
#iterate the loop
while t > 0:
    rem = t % 2
    binary = str(rem) + binary
    t = int(t / 2)

#Display the result
print("Binary equivalent of", num, "is:", binary)
