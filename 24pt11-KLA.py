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
def is_overlapping(r1, r2,s):
  x1, y1, w1, h1 = r1
  x2, y2, w2, h2 = r2
  if x1 + w1 +s+s+s < x2 or x2 + w2 +s+s+s< x1:
    return False
  if y1 + h1 +(pow(3,.5)*s*2)< y2 or y2 + h2+(pow(3,.5)*s*2) < y1:
    return False
  return True


def merge_overlapping_rectangles(rects,s):
  if not rects:
    return []
  merged = True
  while merged:
    merged = False
    new_rects = []
    while rects:
      current = rects.pop(0)
      i = 0
      while i < len(rects):
        if is_overlapping(current, rects[i],s):
          other = rects.pop(i)
          min_x = min(current[0], other[0])
          min_y = min(current[1], other[1])
          max_x = max(current[0] + current[2], other[0] + other[2])
          max_y = max(current[1] + current[3], other[1] + other[3])
          current = [min_x, min_y, max_x - min_x, max_y - min_y]
          merged = True
        else:
          i += 1
      new_rects.append(current)
    rects = new_rects

  return rects
def overlap(a,s):
    n=len(a)
    p = []
    rm = []
    for i in range(n-1):
        for j in range(i+1,n):
            if (((a[i][0]+a[i][2]+s+s)>a[j][0]) and (a[i][1]+a[i][3]+(pow(3,.5)*s))>a[j][1]):
                a[i][3]+=a[j][3]
                a[i][2]+=a[j][2]
                rm.append(j)
                
    print(rm)
    for i in range(n):
        if i not in rm:
            p.append(a[i])
    return p
def recArea(l,h):
    return l*h
#with open("sam.json") as file:
with open("Milestone1_input.json") as file:
    data = json.load(file)
    file.close()
result = []
for i in data:
    s = i["side"]
    temp = []
    hArea = hexArea(s)
    care = list(i["care_areas"])
    care.sort()
    care = merge_overlapping_rectangles(care,s)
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
                fl = 1
                while (yy<(j[1]+j[3]+diag) ):
                    fl = -1
                    temp.append([x,yy])
                    yy += diag*2
                x += 1.5*s
                if (y-diag)>(j[1]-diag):
                    y -= diag
                else:
                    y+=diag
        
    temp.sort()
    result.append(temp)
with open("Milestone1_output.json","w") as file:
    json.dump(result, file, indent=4)
    file.close()