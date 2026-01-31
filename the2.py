"""
m = MOTHER
f = FATHER
b = BABY SITTER
g = GRANDMA
a1 = AUNT
a2 = OTHER AUNT    
n = NEIGHBOUR LADY

"""
# m works 4 days a week ---- 10
# f works weekdays , have 2 days a month (not consecutive) ---- 20
# b ---- 30
# g play card every wednesdays / she can miss only one per month ---- 50
# a1 tuesdays / fridays ---- 32
# a2 cant be one day after a1 ---- 27
# n Monday/Tuesday/Wednesday ---- first = zero, (5**n_d-5)/4

def check_month(M):
   
    cost=[]
    rules=[]
    nmonth=M[:]
    nmonth.insert(5,"*")
    nmonth.insert(6,"*")
    nmonth.insert(12,"*")
    nmonth.insert(13,"*")
    nmonth.insert(19,"*")
    nmonth.insert(20,"*")
    nmonth.insert(26,"*")
    nmonth.insert(27,"*")
    
    m_d=len([x for x in M if x=="m"])
    m_b_d=[index for index, x in enumerate(nmonth) if x=="m"]
    
    if len(m_b_d)==0:
        pass
    elif len(m_b_d)==1:
        cost.append(10)
    else:
        w=[m_b_d[y]-m_b_d[y-1] for y in range(0,len(m_b_d)) if (m_b_d[y]-m_b_d[y-1])%7!=0]
        if w==[]:
            cost.append(m_d*10)
        else:
            rules.append(1)

    f_d=len([x for x in M if x=="f"])
    if f_d > 2:
        rules.append(2)
    elif f_d ==2:
        f_b_d=[s for s, x in enumerate(nmonth) if x=="f"]
        if f_b_d[1]-f_b_d[0]==1:
            rules.append(2)
        else:
            cost.append(f_d*20)
    elif f_d==1:
       cost.append(f_d*20)
    elif f_d==0:
        pass

    b_d=len([x for x in M if x=="b"])
    b_b_d=[index for index, x in enumerate(nmonth) if x=="b"]
    q=[b_b_d[y]-b_b_d[y-1] for y in range(0,len(b_b_d))]
    if len(b_b_d)==0:
        pass
    elif len(b_b_d)==1:
        cost.append(30)
    else:    
        x=q.count(2)
        y=q.count(3)
        cost.append(x*30)
        cost.append(y*60)
        cost.append(b_d*30)

    g_d=len([x for x in M if x=="g"])
    g_b_d=[index for index, x in enumerate(nmonth) if x=="g"]
    
    if g_d==0:
        pass
    elif g_d==1:
        cost.append(50)
    else:
        e=[y for y in g_b_d if y%7==2]
        if len(e)>1:
            rules.append(4)
        else:
            cost.append(g_d*50)

    a1_d=len([x for x in M if x=="a1"])
    a1_b_d=[index for index, x in enumerate(nmonth) if x=="a1"]
    if a1_d==0:
        pass
    elif a1_d==1:
        if a1_b_d[0]%7!=1 and a1_b_d[0]%7!=4:
            rules.append(5)
        else:
            cost.append(32)
    else:
        r=[y for y in a1_b_d if y%7!=1 and y%7!=4]
        if len(r)==0:
            cost.append(a1_d*32)
        else:
            rules.append(5)
    
    a2_d=len([x for x in M if x=="a2"])
    a2_b_d=[index for index, x in enumerate(nmonth) if x=="a2"]
    s=','.join(map(str,nmonth))
    if a2_d==0:
        pass
    elif a2_d==1:
        if a1_b_d.count(a2_b_d[0]-1)==0:
            cost.append(27)
        elif a1_b_d.count(a2_b_d[0]-1)>0:
            rules.append(6)
    elif s.find("a1,a2")!=-1:
        rules.append(6)
    else:
        cost.append(a2_d*27)


    n_d=len([x for x in M if x=="n"])
    n_b_d=[index for index, x in enumerate(nmonth) if x=="n"]
    u=[y for y in n_b_d if y%7==3 or y%7==4]
    if n_d==0:
        pass
    elif len(u)==0:
        cost.append((5**n_d-5)/4)
    elif len(u)!=0:
        rules.append(7)

    if len(rules)!=0:
        return rules
    else:
        return int(sum(cost))