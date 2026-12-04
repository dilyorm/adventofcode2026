import math 
f=open("./input.txt","r")
all=(f.read().strip())
inputs=all.splitlines()

total=0
for barcode in inputs:
    orgbarcode=barcode
    for j in range(1,len(barcode)+1):
        for h in range(len(barcode)-j):
            if barcode[h]==barcode[h+j] or barcode[h+j]=="?":
                barcode=barcode[:h+j]+barcode[h]+barcode[h+j+1:]
            elif barcode[h]=="?":
                barcode=barcode[:h]+barcode[h+j]+barcode[h+1:]
            else:
                barcode=orgbarcode
                break
        else:
            total+=j
            break
print("part1:",total)
huge=""
for barcode in inputs:
    huge+=barcode
barcode=huge
orgbarcode=barcode
total=0
for j in range(1,len(barcode)+1):
            for h in range(len(barcode)-j):
                if barcode[h]==barcode[h+j] or barcode[h+j]=="?":
                    barcode=barcode[:h+j]+barcode[h]+barcode[h+j+1:]
                elif barcode[h]=="?":
                    barcode=barcode[:h]+barcode[h+j]+barcode[h+1:]
                else:
                    barcode=orgbarcode
                    break
            else:
                total+=j
                break
print("part2:",total)
    # ditct={
    #     "o":[0],
    #     "r":[0],
    #     "y":[0],
    #     "g":[0],
    #     "b":[0],
    #     "v":[0]
    # }    
    # for h in range(len(barcode)):
    #     ditct[barcode[h]].append(h+1-ditct[barcode[h]][-1])
    
    