from mpython import *
import random

oled.DispChar(str('2048 -by fdj'), 0, 0, 1,True)
oled.show()

class Game():
    def __init__(self,row=4,col=4,score=0,mode='简单') -> None:
        self.frame=[[0 for i in range(col)]for j in range(row)]
        self.row=row
        self.col=col
        self.mode=mode
        self.score=score
    
    def __str__(self) -> str:
        txt=''
        for line in self.frame:
            for num in line:
                txt+='%-5d'%num
            txt=txt.strip()
            txt+='\n'
        return txt.strip()
    def merge(self,line:list)->list:
        for i in range(len(line)-1):
            for j in range(i+1,len(line)):
                if line[i]==line[j] and sum(line[i:j+1])==line[i]+line[j]:
                    line[i]+=line[j]
                    line[j]=0
                    self.score+=line[i]
        for i in range(len(line)-1):
            j=i+1
            while line[i]==0:
                if line[j]==0 and j==len(line)-1:
                    break
                line[i]+=line[j]
                line[j]=0
                j+=1
        return line
    def up(self):
        for i in range(self.col):
            line=[]
            for j in range(self.row):
                line.insert(self.row-1,self.frame[j][i])
            line=self.merge(line)
            for j in range(self.row):
                self.frame[j][i]=line[j]
    
    def down(self):
        for i in range(self.col):
            line=[]
            for j in range(self.row):
                line.insert(0,self.frame[j][i])
            line=self.merge(line)[::-1]
            for j in range(self.row):
                self.frame[j][i]=line[j]

    def left(self):
        for i in range(self.row):
            line=[]
            for j in range(self.col):
                line.insert(self.col-1,self.frame[i][j])
            line=self.merge(line)
            for j in range(self.row):
                self.frame[i][j]=line[j]

    def right(self):
        for i in range(self.row):
            line=[]
            for j in range(self.col):
                line.insert(0,self.frame[i][j])
            line=self.merge(line)[::-1]
            for j in range(self.row):
                self.frame[i][j]=line[j]
    
    def move(self,op):
        if op=='w':
            self.up()
        elif op=='s':
            self.down()
        elif op=='a':
            self.left()
        elif op=='d':
            self.right()
        
    def illegaldir(self,op,before=None):
        c=0
        temp=self.score
        before=[[num for num in line]for line in self.frame]
        self.move(op)
        if self.frame==before:
            c+=1
        self.frame=[[num for num in line]for line in before]
        self.score=temp
        return c
    
    
    def isover(self)->bool:
        c=0
        temp=self.score
        before=[[num for num in line]for line in self.frame]
        for op in ('w','a','s','d'):
            c+=self.illegaldir(op,before)
        self.score=temp
        return c==4

    def start(self):
        while True:
            zeros=[]
            for i in range(self.row):
                for j in range(self.col):
                    if self.frame[i][j]==0:
                        zeros.append((i,j))
            if zeros:
                i,j=random.choice(zeros)
                self.frame[i][j]=random.choice((2,4))
            oled.fill(0)
            txtlst=[]
            for line in self.frame:
                txt=''
                for num in line:
                    txt+='%-5d'%num
                txtlst.append(txt.strip())
            oled.DispChar(str(txtlst[0]), 0, 0, 1,True)
            oled.DispChar(str(txtlst[1]), 0, 15, 1,True)
            oled.DispChar(str(txtlst[2]), 0, 31, 1,True)
            oled.DispChar(str(txtlst[3]), 0, 47, 1,True)
            oled.DispChar(str(self.score), 80, 0, 1,True)
            oled.show()
            print(self)
            if self.isover():
                break
            op=None
            while not op:
                op=None
                if button_a.is_pressed() and not self.illegaldir('w'):
                    op='w'
                if touchpad_p.is_pressed() and not self.illegaldir('a'):
                    op='a'
                if touchpad_t.is_pressed() and not self.illegaldir('s'):
                    op='s'
                if touchpad_o.is_pressed() and not self.illegaldir('d'):
                    op='d'
            self.move(op)
            
            print('score:',self.score)
        print('Game Over!')

g=Game()
g.start()