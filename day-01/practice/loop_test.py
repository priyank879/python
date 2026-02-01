
for i in range(5):

    env = input ("enter the eniveronment:")

    print ("the user input env is:", env)

    if env == "prd":
        print("don't deploy on friday")
    elif env == "stg":
        print("take backup & and test well")
        print("safe to deploy")
    elif env == "test":
        print ("deploy on sunday")
    else:
        print("safe to deploy any day")

