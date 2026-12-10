import os,sys

def solve_one(rows,R,C):
    stride=C+2
    pad=b'#'*stride
    grid=bytearray(pad)
    for r in rows:
        grid+=b'#'+r+b'#'
    grid+=pad
    start=grid.find(83)  # S
    goal=grid.find(69)   # E
    grid[start]=35
    frontier=[start];dist=0
    while frontier:
        dist+=1
        nxt=[];ap=nxt.append;g=grid
        for p in frontier:
            for q in (p-1,p+1,p-stride,p+stride):
                if q==goal:
                    return dist
                if g[q]!=35:
                    g[q]=35;ap(q)
        frontier=nxt
    return -1

def main():
    try:
        name=os.listdir('/input')[0]
        data=open('/input/'+name,'rb').read()
    except Exception:
        name=None;data=sys.stdin.buffer.read()
    lines=data.splitlines()
    if not lines:
        out=''
    else:
        t=int(lines[0]);idx=1;res=[];push=res.append
        for _ in range(t):
            while idx<len(lines) and not lines[idx].strip():idx+=1
            if idx>=len(lines):break
            R,C=map(int,lines[idx].split());idx+=1
            rows=lines[idx:idx+R];idx+=R
            push(str(solve_one(rows,R,C)))
        out='\n'.join(res)+'\n'
    if name:
        os.makedirs('/output',exist_ok=True)
        open('/output/'+name[:-3]+'.out','w').write(out)
    else:
        sys.stdout.write(out)
main()
