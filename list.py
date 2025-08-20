num=list(range(2000,3201))

result=[]

for x in num:
    if x%7==0 and x%5!= 0:
     result.append(str(x))


print(",".join(result))        