from graphics import*
import csfile2 as c

d2={"saloni":"SALoni@123","harshita":"HARshi@123"}
def func5():
    win=GraphWin("ask doubt",900,750)
    win.setBackground("orange")
    c.text(60,135,"physics",win)
    c.text(60,375,"chemistry",win)
    c.text(60,605,"mathematics",win)
    ent1=c.entry(370,137,60,win)
    ent2=c.entry(370,375,60,win)
    ent3=entry(370,605,60,win)
    button1=c.rectangle(770,120,850,150,"yellow",win)
    button2=c.rectangle(770,360,850,390,"yellow",win)
    button3=c.rectangle(770,590,850,620,"yellow",win)
    button4=c.rectangle(850,720,890,740,"yellow",win)
    c.text(800,135,"submit",win)
    c.text(800,375,"submit",win)
    c.text(800,605,"submit",win)
    c.text(870,730,"back",win)
    while True:
        cp=win.getMouse()
        if cp is None:
            pass
        elif c.inside(cp,button1):
            c.text(360,700,"*your doubt has been successfully submitted",win,"red")
        elif c.inside()

def func4():
    win=GraphWin("live interactive classes:shedule",900,750)
    win.setBackground("white")
    c.text(220,40,"live interactive classes",win,"black","courier",30)
    c.text(80,120,"shedule",win,"black","courier",25)
    c.rectangle(50,320,860,480,"white",win)
    c.text(710,380,"""physics
   5:00 pm""",win,"black","courier",30)

    
    c.text(710,455,"day:mon,tue,fri",win,"black","courier",15)
    c.text(320,400,"""  by raghav pandey
     (physics masterteacher)

      15+teaching experience
    qualified gate
                    mentored 7000+ students for jee,neet""",win)
    c.rectangle(50,146,860,310,"white",win)
    c.image(160,400,"img25.png",win)
    
    c.text(710,215,"""chemistry
  5:00 pm""",win,"black","courier",30)
    c.image(160,228,"img24.png",win)    
    c.text(710,289,"day:wed,thu,sat",win,"black","courier",15)
    c.text(320,230,"""  by alakh sir
     (chemistry masterteacher)

           20+teaching experience
         qualified gate
                     mentored 10000+ students for jee,neet""",win)
    c.rectangle(50,490,860,640,"white",win)
    c.text(710,549,"""mathematics
    6:45 pm""",win,"black","courier",30)
    c.image(160,564,"img23.png",win)
    c.text(710,620,"day:mon,tue,thu",win,"black","courier",15)
    c.text(320,560,"""  by ria rathore
        (mathematics masterteacher)

        20+ teacher experience
      qualified jee
                mentored 5000+ students for jee""",win)

    button=c.rectangle(850,720,890,740,"yellow",win)
    while True:
        cp=win.getMouse()
        if c.inside(cp,button):
            win.close()
            func3()
        else:
            pass
   

    
    
    
    
def func3():
    win=GraphWin("vedantu:learning environment",900,750)
    win.setBackground("white")
   
    c.text(160,430,"""mathematics|conic sections|
 today,6:45pm""",win)
    c.text(440,430,"""  physics|waves|today,
    5:00pm""",win)
    
    c.text(140,180,"upcoming classes",win,"black","courier",17)
    c.rectangle(30,200,300,410,"white",win)
    c.rectangle(310,200,580,410,"white",win)
    c.rectangle(0,0,900,150,"orange",win)
    c.rectangle(780,190,840,230,"white",win)
    c.rectangle(60,530,240,730,"white",win)
    c.rectangle(260,530,440,730,"white",win)
    c.rectangle(460,530,640,730,"white",win)
    c.text(150,100,"vedantu",win,"white","courier",36)
    c.image(150,610,"img20.png",win)
    button1=c.rectangle(800,200,820,210,"yellow",win)
    button2=c.rectangle(60,690,240,730,"yellow",win)
    button3=c.rectangle(460,690,640,730,"yellow",win)
    button4=c.rectangle(850,720,890,740,"yellow",win)
    button5=c.rectangle(260,690,440,730,"yellow",win)
    c.text(100,710,"ask doubt",win)
    c.text(810,220,"view all",win,"blue","courier",9)
    c.text(320,710,"my assingment",win)
    c.text(500,710,"""add
    microcourse""",win)
    c.text(870,730,"back",win)
    c.image(160,310,"img23.png",win)
    c.image(460,310,"img25.png",win)
    c.image(550,610,"img7.gif",win)
    c.image(350,610,"img11.png",win)
    while True:
        cp=win.getMouse()
        if cp is None:
            pass
        elif c.inside(cp,button5):
            win.close()
            func2()
        elif c.inside(cp,button1):
            win.close()
            func4()
        elif c.inside(cp,button2):
            win.close()
            
    
    
    
    
    
def func2():
    win=GraphWin("sign in",700,700)
    win.setBackground("yellow")
    c.text(300,20,"sign in",win)
    c.text(40,70,"username",win)
    c.text(40,140,"password",win)
    ent1=c.entry(150,100,"25",win)
    ent2=c.entry(150,180,"25",win)
    button1=c.rectangle(200,400,500,440,"orange",win)
    button2=c.rectangle(650,670,690,690,"orange",win)
    c.text(340,420,"sign in",win)
    c.text(670,680,"back",win)
    c.text(120,200,"*enter a valid password",win,"red")

    while True:
        cp=win.getMouse()
        if cp is None:
            pass
        elif c.inside(cp,button2):
            win.close()
            func1()
        elif c.inside(cp,button1):
            a=ent1
            b=ent2
            for i in d2:
       
                if a=="" or b=="":
                        c.text(380,460,"entry required",win2,"red")
                elif i!=a:
                    c.text(380,460,"invalid username",win2,"red")    
                elif d2[i]!=b:
                    c.text(380,460,"invalid password",win2,"red")
                   
                else:
                    win.close()
                    func3()
    

def func1():
    win=GraphWin("vedantu",900,700)
    win.setBackground("orange")
    c.circle(450,350,150,win1,"orange")
    c.poly(win)
    button1=c.rectangle(480,51,580,85,"yellow",win)
    button2=c.rectangle(601,51,700,85,"yellow",win)
    button3=c.rectangle(850,670,890,690,"yellow",win)
    c.text(524,70,"sign in",win)
    c.text(650,70,"sign up",win)
    c.text(870,680,"exit",win)
    while True:
        cp=win.getMouse()
        if cp is None:
            pass
        elif c.inside(cp,button3):
            win.close()
        elif c.inside(cp,button1):
            win.close()
            func2()
        #elif c.inside(cp,button2):
            
            



