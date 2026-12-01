f=open("./input.txt","r")
all=(f.read().strip())
inputs=all.splitlines()
dictid={}
for id in inputs:
    if id not in dictid:
        dictid[id]=1
    else:
        dictid[id]+=1
newdict=list((dict(sorted(dictid.items(),key=lambda item: item[1], reverse=True))).keys())

print(*newdict[:3])
mul=1
for j in newdict[:3]:
    mul*=int(j)
print(mul)
print(*newdict[-3:])
lmul=1
for j in newdict[-3:]:
    lmul*=int(j)
print(lmul)