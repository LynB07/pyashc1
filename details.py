# f = open("mydata.txt", "x")
with open("mydata.txt","w")as f:
    f.write("Lyn 234 54 Kitale")
    
with open("mydata.txt","r") as f:
  print(f.read())