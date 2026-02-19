name="hello"
result=[]
for i in range(len(name)-1,-1,-1): 
    result.append(name[i])
print("".join(result))