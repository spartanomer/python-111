upperlist = []
def parents(lst, person):
    global upperlist
    childlist = []
    for i in range(1, len(lst)):
        if type(lst[i]) == str:
            childlist.append(lst[i])
        else:
            childlist.append(lst[i][0])
    if person in childlist:
        return lst
    else:
        for j in range(len(lst)):
            if type(lst[j]) == list:                
                if parents(lst[j], person) != []:
                    return parents(lst[j], person)
    return []            

def brothers(lst,person):
    bronames=[]
    a=parents(lst,person)
    for i in range(1,len(a)):
        if type(a[i])==list:
            bronames.append(a[i][0])
        else:
            bronames.append(a[i])
    if person in bronames:
        bronames.remove(person)      

    nbronames = bronames.copy()
    for j in nbronames:
        if j.lower()!=j:
            bronames.remove(j)

    return bronames

def sisters(lst,person):
    sisnames=[]
    b=parents(lst,person)
    for i in range(1,len(b)):
        if type(b[i])==list:
            sisnames.append(b[i][0])
        else:
            sisnames.append(b[i])
    if person in sisnames:
        sisnames.remove(person) 

    nsisnames = sisnames.copy()
    for j in nsisnames:
        if j.lower()==j:
            sisnames.remove(j)

    return sisnames

def siblings(lst,person):
    return brothers(lst,person)+sisters(lst,person)

def uncles(lst, person): 
    if parents(lst, person):
        return brothers(lst, parents(lst, person)[0])
    else:
        return []

def aunts(lst, person): 
    if parents(lst, person):
        return sisters(lst, parents(lst, person)[0])
    else:
        return []
    
def children(lst, person):
    childnames = []
    childs = []
    def find(sublist):
        nonlocal childnames
        if sublist and sublist[0] == person:
            childnames.extend(sublist[1:])
        for i in sublist[1:]:
            if type(i) == list:
                find(i)
    find(lst)

    for j in childnames:
        if type(j) == list:
            childs.append(j[0])
        else:
            childs.append(j)

    return childs

def cousins(lst, person):
    cousinnames = []
    for i in uncles(lst,person):
        cousinnames.extend(children(lst,i))
    for j in aunts(lst,person):
        cousinnames.extend(children(lst,j))

    return list(set(cousinnames))