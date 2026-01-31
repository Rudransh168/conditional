bp=int(input("enter yhe buying price :"))
sp=int(input("enter the selling price"))
if bp<sp :
    print("you got a profit of",sp - bp)
else:
    print("you got a loss of",bp - sp)