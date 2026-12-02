f=open("./input.txt","r")
inputs=(f.read().strip())
dict={
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}
last=0
counter=0
for j in inputs:
    if last==dict[j]:
        counter+=6
    elif last<dict[j]:
        counter+=dict[j]-last
        last=dict[j]
    else:
        counter+=dict[j]+(6-last)
        last=dict[j]
print(counter)
newoptimal=""
current=0
last=0
counter2=0
setinputs=set(inputs)
for h in setinputs:
    counter2+=((inputs.count(h)-1)*6)
setinputs=list(setinputs)
print(setinputs)
while setinputs!=[]:
    maxm=0
    currentmax=""
    for j in setinputs:
        print(j)
        if last==dict[j]:
            maxm=6
            currentmax=j
            break
        elif last<dict[j]:
            if (dict[j]-last)>maxm:
                maxm=dict[j]-last
                currentmax=j
        else:
            if (dict[j]+(6-last))>maxm:
                            maxm=dict[j]+(6-last)
                            currentmax=j
    counter2+=maxm
    print(maxm)
    print(counter2)
    setinputs.remove(currentmax)
    print(setinputs)
    last=dict[currentmax]
print(counter2)