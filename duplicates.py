def remove_duplicates(lst):
    unique_lst=[]
    for i in lst:
        if i not in unique_lst:
            unique_lst.append(i)
        
    return unique_lst
lst=[1,2,2,3,3,4]
print(remove_duplicates(lst))