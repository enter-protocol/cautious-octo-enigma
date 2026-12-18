import csv
COLS = ["name","slot","status","age","wage_eur_m","contract","foot",
 "acc","pace","agi","bal","sta","str","jr","natfit","fin","hea","dri","pas","vis","tec","cro","ft",
 "mar","tac","pos","ant","cmp","con","dec","det","fla","otb","tea","wr",
 "han","ref","ar","coa","comm","kic","o1v1"]
P = []
def add(name, slot, status, age, wage, contract, foot, **a):
    d = dict(name=name,slot=slot,status=status,age=age,wage_eur_m=wage,contract=contract,foot=foot)
    d.update(a); P.append(d)

add("Dearnley","GK","signed",28,2300,"30/6/27","", acc=11,agi=12,jr=15,ant=11,con=12,han=12,ref=10,ar=14,coa=12,o1v1=12)
add("Heath","GK","signed",19,3200,"30/6/28+1","", acc=8,agi=15,jr=17,sta=4,ant=6,con=13,det=18,vis=6,han=7,ref=13,ar=17,coa=12,comm=8,o1v1=12)
add("Hill","WBL","signed",22,6250,"30/6/28","", acc=14,pace=14,agi=11,sta=11,str=8,cro=10,dri=10,tec=8,mar=10,tac=9,pos=8,det=16,wr=11)
add("Rollin Menayese","CB","signed",28,2800,"30/6/27","", acc=9,pace=10,str=13,jr=14,hea=10,mar=11,tac=10,pos=12,ant=10,con=9)
add("Beals","CB","signed",22,2200,"30/6/27","", acc=10,pace=10,str=12,jr=12,hea=11,mar=11,tac=11,pos=11,pas=8,vis=4,dri=7)
add("Kieran Coates","WBR","signed",24,2800,"30/6/27","", acc=14,pace=14,sta=11,mar=7,tac=10,pos=9,cro=9,det=13)
add("Mike Calveley","DM","signed",27,1600,"30/6/27","", acc=9,pace=9,sta=12,str=11,jr=12,tac=13,pos=10,ant=10,pas=10,vis=9,wr=13)
add("Archie Whitehall","MPM","signed",20,4000,"30/6/29","", acc=11,pace=12,agi=11,bal=11,sta=11,str=11,jr=11,natfit=11,fin=10,dri=10,pas=12,vis=9,tec=11,cro=11,ft=10,dec=10,otb=9)
add("Max Howells","IF-L","signed",21,2800,"30/6/28","right", acc=14,pace=12,fin=9,dri=12,cro=10,ft=8,ant=11,otb=6,cmp=7)
add("Jerome Richards","IF-R","loan Derby",20,250,"30/6/27","left fairly strong", acc=14,pace=10,agi=13,fin=6,dri=12,pas=14,tec=11,cro=10,ft=12,otb=10)
add("Adriel Walker","CHF","loan Stoke",21,500,"30/6/27","", acc=14,pace=13,fin=10,str=11,dri=13,tec=11,ft=11,cmp=11,otb=13,wr=12,con=2)
add("Dan Savage","CFD","part-time",21,100,"30/6/27","", acc=12,pace=12,fin=11,str=11,hea=6,jr=5,cmp=10,con=10,otb=10,ant=8,wr=9)
add("Hayden Pickard","WBL","bench",21,2000,"30/6/27","", acc=12,pace=12,cro=10,dri=10,mar=7,tac=7,det=17)
add("Taylor Anderson","WBR","loan",22,1100,"30/6/27","", acc=12,pace=12,mar=7,tac=11,ant=4,con=5,pos=7)
add("Tom Moore","CB/DM","bench",27,1000,"30/6/27","", acc=8,pace=8,str=6,jr=14,hea=10,mar=9,tac=10,pos=7,wr=7)
add("Aidon Shehu","CM","bench",20,1600,"30/6/27","", acc=11,pace=11,dri=10,pas=10,vis=9,wr=13)
add("Marshall Francis","AML","bench",21,2400,"30/6/29","right", acc=13,pace=13,agi=13,str=1,fin=9,dri=10,pas=13,vis=6,tec=9,cro=7,ant=8,cmp=9,dec=12,otb=9,tea=7,wr=8)
add("Arian Allen","ST","loan",19,1800,"30/6/27","", acc=13,pace=13,sta=5,str=5,fin=12,dri=11,ft=11,pas=6,tec=10,ant=7,cmp=8,otb=6,wr=9)
add("Peter Thomas","ST","loan",None,2600,"30/6/27","", acc=12,pace=12,str=11,jr=11,fin=9,hea=7)
add("Mackenzie Heaney","IF-R","bench",27,2300,"30/6/27","left", acc=12,pace=12,fin=6,dri=11,pas=8,tec=10,cmp=7,con=8,fla=11,otb=9,wr=10)
add("Mondal","IF-R","bench",29,2200,"30/6/27","left")
with open("squad.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=COLS); w.writeheader()
    for d in P: w.writerow({c:d.get(c,"") for c in COLS})
print("wrote", len(P), "players")
