import random

from .errors import GenerationError


def sizecheck(size:int):
    if size<0:
        raise GenerationError("Wrong value for size")

def randgen(size:int,seed:int | None=None):
    sizecheck(size)
    rnd=random.Random(seed)
    return [rnd.randint(-1000,1000) for el in range(size)]

def sortedgen(size:int,seed:int | None=None):
    sizecheck(size)
    arr=randgen(size,seed)
    arr.sort()
    return arr

def reversegen(size:int,seed:int | None=None):
    sizecheck(size)
    arr=sortedgen(size,seed)
    arr.reverse()
    return arr

def quitesortgen(size:int,left:int=20,seed:int | None=None):
    sizecheck(size)
    if left<=0:
        raise GenerationError("Wrong value for ammouth of left elements")
    if left>size:
        raise GenerationError(f"More left than size - {left}>{size}")
    arr=sortedgen(size,seed)
    rnd=random.Random(seed)
    swaps=max(1,size//left)
    for el in range(swaps):
        i=rnd.randint(0,size-1)
        j=rnd.randint(0,size-1)
        arr[i],arr[j]=arr[j],arr[i]
    return arr


def lotofdpcgen(size:int,unique:int=10,seed:int | None=None):
    sizecheck(size)
    if unique<=0:
        raise GenerationError("Wrong value for ammouth of unique values")
    if unique>size:
            raise GenerationError(f"More left than size - {unique}>{size}")
    rnd=random.Random(seed)
    unique_values=[rnd.randint(-1000,1000) for num in range(unique)]
    return [rnd.choice(unique_values) for num in range(size)]