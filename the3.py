import math
def area(Q, T):
    q1x=Q[0][0]
    q1y=Q[0][1]
    q2x=Q[1][0]
    q2y=Q[1][1]
    q3x=Q[2][0]
    q3y=Q[2][1]
    q4x=Q[3][0]
    q4y=Q[3][1]

    t1x=T[0][0]
    t1y=T[0][1]
    t2x=T[1][0]
    t2y=T[1][1]
    t3x=T[2][0]
    t3y=T[2][1]

    q1=(q1x,q1y)
    q2=(q2x,q2y)
    q3=(q3x,q3y)
    q4=(q4x,q4y)
    t1=(t1x,t1y)
    t2=(t2x,t2y)
    t3=(t3x,t3y)

    l1=[q1,q2]
    l2=[q2,q3]
    l3=[q3,q4]
    l4=[q4,q1]

    l5=[t1,t2]
    l6=[t2,t3]
    l7=[t3,t1]

    inter=[]
    edges_qua=[l1,l2,l3,l4]    
    edges_tri=[l5,l6,l7]
    for i in edges_qua:
        for j in edges_tri:
            inter+=eq(i,j)
    for k in range(len(Q)):
        if ctrl(Q[k], T[0], T[1], T[2]):
            inter.append(Q[k])
    for p in range(len(T)):
        if ctrl(T[p], Q[1], Q[2], Q[3]):
            inter.append(T[p])
    for g in range(len(T)):
        if ctrl(T[g], Q[0], Q[1], Q[3]):
            inter.append(T[g])
    if len(inter) != 0:
        sumx=0
        for f in range (len(inter)):
            sumx+=inter[f][0]
        sumy=0
        for d in range (len(inter)):
            sumy+=inter[d][1]
        cp=(sumx/len(inter),sumy/len(inter))

        def ang(point, cp):
            x, y = point
            ref_x, ref_y = cp
            angle = math.atan2(y - ref_y, x - ref_x)
            angle = (angle + 2 * math.pi) % (2 * math.pi)
            return angle

        def srt(points, cp):
            sorted_points = sorted(points, key=lambda point: ang(point, cp))
            return sorted_points
        srtinter = srt(inter,cp)
        srtinteradd = srtinter + [srtinter[0]]
        def ar(ver):
            n = len(ver)
            area = 0
            for i in range(n-1):
                x1, y1 = ver[i]
                x2, y2 = ver[(i + 1)]

                area += (x1 * y2 - x2 * y1)

            area = abs(area) / 2
            return area
        return ar(srtinteradd)
    else:
        return 0

def eq(linea,lineb):
        
        if linea[1][0]-linea[0][0]==0 and lineb[1][0]-lineb[0][0]==0:
            return []
        elif linea[1][0]-linea[0][0]==0:
            
            mlineb=(lineb[1][1]-lineb[0][1])/(lineb[1][0]-lineb[0][0])
            x=linea[0][0]
            y=mlineb*(linea[0][0]-lineb[0][0])+lineb[0][1]
            if max(linea[0][0],linea[1][0])>=x>=min(linea[0][0],linea[1][0]) and max(linea[0][1],linea[1][1])>=y>=min(linea[0][1],linea[1][1]) and max(lineb[0][0],lineb[1][0])>=x>=min(lineb[0][0],lineb[1][0]) and max(lineb[0][1],lineb[1][1])>=y>=min(lineb[0][1],lineb[1][1]):
                
                return [(x,y)]
            else:
                return []
        elif lineb[1][0]-lineb[0][0]==0:
            mlinea=(linea[1][1]-linea[0][1])/(linea[1][0]-linea[0][0])
        
            x=lineb[0][0]
            y=mlinea*(lineb[0][0]-linea[0][0])+linea[0][1]
            if max(linea[0][0],linea[1][0])>=x>=min(linea[0][0],linea[1][0]) and max(linea[0][1],linea[1][1])>=y>=min(linea[0][1],linea[1][1]) and max(lineb[0][0],lineb[1][0])>=x>=min(lineb[0][0],lineb[1][0]) and max(lineb[0][1],lineb[1][1])>=y>=min(lineb[0][1],lineb[1][1]):
                
                return [(x,y)]
            else: 
                return []
        else:
            mlinea=(linea[1][1]-linea[0][1])/(linea[1][0]-linea[0][0])
            mlineb=(lineb[1][1]-lineb[0][1])/(lineb[1][0]-lineb[0][0])
            if mlinea==mlineb:
                return []
            else:
                if mlinea != 0 and mlineb != 0:  
                    x= (mlinea*linea[0][0]-mlineb*lineb[0][0]+lineb[0][1]-linea[0][1])/(mlinea-mlineb)
                    y=mlinea*(x-linea[0][0])+linea[0][1]
                elif mlinea == 0:
                    y = linea[1][1]
                    x = (mlinea*linea[0][0]-mlineb*lineb[0][0]+lineb[0][1]-linea[0][1])/(mlinea-mlineb)
                elif mlineb == 0:
                    y = lineb[0][1]
                    x = (mlinea*linea[0][0]-mlineb*lineb[0][0]+lineb[0][1]-linea[0][1])/(mlinea-mlineb)
                if  max(linea[0][0],linea[1][0])>=x>=min(linea[0][0],linea[1][0]) and max(linea[0][1],linea[1][1])>=y>=min(linea[0][1],linea[1][1]) and max(lineb[0][0],lineb[1][0])>=x>=min(lineb[0][0],lineb[1][0]) and max(lineb[0][1],lineb[1][1])>=y>=min(lineb[0][1],lineb[1][1]):
                  
                    return [(x,y)]
            return []
def ctrl(point, v1, v2, v3):
    z = (v2[0]-v1[0])*(v3[1]-v1[1])-(v3[0]-v1[0])*(v2[1]-v1[1])
    z1 = ((point[0]-v1[0])*(v2[1]-v1[1]-(v3[1]-v1[1]))+(point[1]-v1[1])*(v3[0]-v1[0]-(v2[0]-v1[0]))+(v2[0]-v1[0])*(v3[1]-v1[1])-(v3[0]-v1[0])*(v2[1]-v1[1]))/z
    z2 = ((point[0]-v1[0])*(v3[1]-v1[1])-(point[1]-v1[1])*(v3[0]-v1[0]))/z
    z3 = ((point[1]-v1[1])*(v2[0]-v1[0])-(point[0]-v1[0])*(v2[1]-v1[1]))/z
    if 0 <= z1 <= 1 and 0 <= z2 <= 1 and 0 <= z3 <= 1:
        return True
    else:
        False
