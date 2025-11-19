list_1=[10,20,30,40]
list2=[30,40,50,60]
def find_common(list1,list2):
    common=[]
    for i in list1:
        if i in list2 and i not in common:
            common.append(i)


    return common
result=find_common(list_1,list2)
print(result)
