info = {
    "name" : "shubham",
    "city" : "jaipur",
    "qualification" : "btech",
    "age" : 29,
    "salary" : 22.5,
    "married" : True,
    "favourites" : ["teaching","movies",18]

}
print("i live in",info["city"])
print("my name is",info.get("name"))

info.update ({"channel" : "Trainwithshubham"})


for key,value in info.items():
    print(key,value)