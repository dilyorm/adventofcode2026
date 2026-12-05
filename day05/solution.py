f=open("./test.txt","r")
inputs=list((f.read().strip()).split())
print(inputs)
def process(initial1,action1):
                         action1=action1[1:-1]
                         if "/" in action1 :
                              initial1//=int(action1[1:])
                         elif "*" in action1:
                              initial1*=int(action1[1:])
                         elif "bksp"==action1:
                              initial1//=10
                         elif "oct"==action1:
                              initial1=int(format(initial1, 'o'))
                         elif "->" in action1:
                              initial1=int(str(initial1).replace(action1.split("->")[0],action1.split("->")[1]))
                         else:
                              initial1*=10
                              initial1+=int(action1)
                         return initial1
uniqueset=set()
for i in range(len(inputs)):
    for j in range(i,len(inputs)):
        for h in range(j,len(inputs)):
            initial=0
            for action in [inputs[i],inputs[j],inputs[h]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
            initial=0
            for action in [inputs[j],inputs[h],inputs[i]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
            initial=0
            for action in [inputs[h],inputs[j],inputs[i]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
            initial=0
            for action in [inputs[h],inputs[i],inputs[j]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
            initial=0
            for action in [inputs[j],inputs[i],inputs[h]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
            initial=0
            for action in [inputs[i],inputs[h],inputs[j]]:
                    initial=process(initial,action)
                    uniqueset.add(initial)
initial=0
uniqueset.add(initial)
print(sum(list(uniqueset)))
uniqueset2=set()
uniqueset2.add(0)
prevl=0
while prevl!=len(uniqueset2):
    prevl=len(uniqueset2)
    for i in inputs:
        newelems=set()
        for j in uniqueset2:
           new=process(j,i)
           if len(str(new))<=4:
                newelems.add(new)
        for h in newelems:
            uniqueset2.add(h)
print(sum(uniqueset2))