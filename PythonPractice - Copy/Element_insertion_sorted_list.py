a= int(input("Enter number to be inserted in sorted list:"))
Val_list =[10,20,30,40,80,300,600]

#print(Val_list.insert(5,100))
for i in range(len(Val_list)):
    if (a<Val_list[i]):
        Val_list.insert(i,a)
        break
    else:
        continue
print(Val_list)