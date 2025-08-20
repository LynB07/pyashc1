name=input("Enter a sequence of names separated with hyphens:")
name_list=name.split("-")
name_list.sort()
result="-".join(name_list)
print(result)

