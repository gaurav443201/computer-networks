dataword = input("ENTER THE DATAWORD IN BINARY : ")
divisor = input("ENTER DIVISOR IN BINARY : ")

argumented_dataword = dataword + "0"*(len(divisor)-1)
print("ARGUMENTED DATAWORD:", argumented_dataword)

dividend = list(argumented_dataword)
divisor = list(divisor)

for i in range(len(dividend) - len(divisor) + 1):
    if dividend[i] == '1':
        for j in range(len(divisor)):
            dividend[i+j] = str(int(dividend[i+j] != divisor[j]))
    else:                    
        continue

remainder = "".join(dividend[-(len(divisor)-1):])

print("CRC REMAINDER:", remainder)

con = list(remainder)
if '0' in con :
    print("ERROR IS HAPPENING")
else :
    print("NO ERROR ")
    

transmitted_message = dataword + remainder
print("TRANSMITTED MESSAGE:", transmitted_message)

con = list()

