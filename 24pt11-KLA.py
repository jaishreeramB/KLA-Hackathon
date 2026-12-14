import json
from pprint import pprint

def hexArea(a):
    return (3*(pow(3,.5)*.5)*(a*a))
def hexCoord(x,y,s):
    co = [[x+s,y],
          [x-s,y],
          [x+(s/2.0),y+((pow(3,.5)/2.0)*s)],
          [x+(s/2.0),y-((pow(3,.5)/2.0)*s)],
          [x-(s/2.0),y+((pow(3,.5)/2.0)*s)],
          [x-(s/2.0),y-((pow(3,.5)/2.0)*s)]]
    return co
def recArea(l,h):
    return l*h
with open("sam.json") as file:
#with open("Milestone1_input.json") as file:
    data = json.load(file)
    file.close()
result = []
for i in data:
    s = i["side"]
    temp = []
    hArea = hexArea(s)
    care = list(i["care_areas"])
    care.sort()
    for j in care:
        rArea = recArea(j[2], j[3])
        if rArea<=((s**2)*(3**.5)):
            x = ((j[0]*2)+j[2])/2.0
            y = ((j[1]*2)+j[3])/2.0
            temp.append([x,y])
        else:
            diag = s*(pow(3,.5))/2.0
            x = j[0]+(s/2.0)
            y = j[1]+diag
            while(x<(j[0]+j[2]+s)):
                yy = y
                while (yy<(j[1]+j[3]+diag)):
                    temp.append([x,yy])
                    yy += diag*2
                x += 1.5*s
                y -= diag
    temp.sort()
    result.append(temp)
with open("Milestone1_output.json","w") as file:
    json.dump(result, file, indent=4)
    file.close()