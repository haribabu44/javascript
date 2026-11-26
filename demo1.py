with open("demo.txt","w") as f:
    f.write("hello everyone this is hari")
with open("demo.txt","r+") as f:
    f.seek(0)
    data=f.read()
print(data) 
with open("demo.txt","a+") as f:
    f.write("hari is such a bad and ugly guy in my college")  
    f.seek(0)
    data=f.read()
    print(data)     