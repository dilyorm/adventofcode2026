f=open("./input.txt","r")
all=(f.read().strip())
inputs=all.splitlines()
sil=[]
for i in range(len(inputs)):
    sil1=[]
    for j in range(len(inputs)):
        if inputs[i][j]=="#":
            sil1.append(j)
    
    sil.append(sil1)
counter=0
print(sil)
for i in range(len(sil)):
    for j in range(i+1,len(sil)):
        for h in range(len(sil[i])):
            if sil[i][h] in sil[j] and (sil[i][h]+j-i) in sil[i] and (sil[i][h]+j-i) in sil[j]:
                counter+=1
print(counter)