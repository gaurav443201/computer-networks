print("THIS IS SELECTIVE REPEAT ")

sender = [0,1,2,3,4,5,6,7,8,9,10]

receiver = []

i = 0
while i < len(sender):
    ch = int(input(f"DO YOU WANT TO SEND FRAME {i}? (1=YES, 0=LOST): "))

    if ch == 1:
        receiver.append(sender[i])
        print(f"FRAME {i} SENT SUCCESSFULLY TO RECEIVER\n")
        i += 1  
    elif ch == 0:
        print(f"THE FRAME {i} IS LOST \n")
        print("ONE FRAME IS LOST SO WE ARE TO THAT SELECTIED FRAME THAT IS LOST \n")
    else:
        print("INVALID INPUT GIVE INPUT IN 1 OR 0 \n")

print("THE FRAMES IN RECEIVER ARE:", receiver)








































