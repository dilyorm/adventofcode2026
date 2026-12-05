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
counter1=counter
counter=0
dists=[]
uniques=[]
for i in range(len(sil)):
    for j in range(i+1,len(sil)):
        for h in range(len(sil[i])):
            current=[]
            for k in range(len(sil[j])):
                if sil[j][k] in current:
                    continue
                if abs(sil[i][h]-sil[j][k])>=(j-i):
                    maxi=abs(sil[i][h]-sil[j][k])
                    mini=j-i
                    a=maxi-mini
                    try:
                        if sil[i][h]>=sil[j][k]:
                            if inputs[j+maxi][sil[i][h]-a]=="#" and inputs[j+a][sil[i][h]+mini]=="#" and (sil[i][h]-a)>=0:
                                counter+=1
                                if a==0:
                                    current.append(sil[i][h]+mini)
                                print(sil[i][h], i)
                                print(sil[j][k], j)
                        else:
                            if inputs[j+maxi][sil[i][h]+a]=="#" and inputs[j+a][sil[i][h]-mini]=="#" and (sil[i][h]-mini)>=0:
                                counter+=1
                                if a==0:
                                    current.append(sil[i][h]-mini)
                                print(sil[i][h], i)
                                print(sil[j][k], j)
                    except:
                        continue
print(counter+counter1)