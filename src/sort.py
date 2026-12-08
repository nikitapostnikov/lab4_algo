def bubble_sort(ls:list):
    n=len(ls)
    for i in range(n):
        for j in range(n-i-1):
            if ls[j]>ls[j+1]:
                ls[j],ls[j+1]=ls[j+1],ls[j]
    return ls

def quick_sort(ls:list):
    if len(ls)<=1:
        return ls
    pivot=ls[len(ls)//2]
    left=[x for x in ls if x<pivot]
    middle=[x for x in ls if x==pivot]
    right=[x for x in ls if x>pivot]
    result = quick_sort(left) + middle + quick_sort(right)
    ls[:]=result
    return ls
