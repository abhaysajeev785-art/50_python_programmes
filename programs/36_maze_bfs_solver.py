from collections import deque
maze=[[0,0,1,0],[1,0,1,0],[0,0,0,0],[0,1,1,0]]; start=(0,0); goal=(3,3)
q=deque([(start,[start])]); seen={start}
while q:
 (r,c),path=q.popleft()
 if (r,c)==goal: print("Path:",path); break
 for nr,nc in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
  if 0<=nr<4 and 0<=nc<4 and maze[nr][nc]==0 and (nr,nc) not in seen:
   seen.add((nr,nc)); q.append(((nr,nc),path+[(nr,nc)]))
else: print("No path")
