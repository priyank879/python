def sum_of_num():
    num1 = int(input("enter the number 1: "))
    num2 = int(input("enter the number 2: "))
    sum = num1 + num2
    print(sum)
env = input ("enter the eniveronment:")

print ("the user input env is:", env)

if env == "prd":
    sum_of_num()    


def take_backup():
    print("backuo script started......")

    
day = input("enter the day: ")


if day == "monday": 
    take_backup()
