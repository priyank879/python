cloud = input("enter the service (aws,utho,azure,gcp):")
print("this is cloud service:",cloud)

if cloud == "aws":
    print("market leader")
elif cloud == "utho":
    print("indian cloud")
elif cloud == "azure" or cloud == "gcp":
    print("devops mnc use")
else:
    print("baaki sb timepass")
