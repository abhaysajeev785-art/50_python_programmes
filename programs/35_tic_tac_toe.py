b=[" "]*9; wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]; player="X"
for _ in range(9):
 print("\n".join("|".join(b[i:i+3]) for i in (0,3,6)))
 try: m=int(input(player+" position 1-9: "))-1
 except ValueError: continue
 if m not in range(9) or b[m]!=" ": continue
 b[m]=player
 if any(all(b[i]==player for i in w) for w in wins): print(player,"wins"); break
 player="O" if player=="X" else "X"
else: print("Draw")
