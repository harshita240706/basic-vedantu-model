

 

d2={"saloni":"SALoni@123","harshita":"HARshi@123"}
from graphics import*

#win 1
def main():
    def func5():
        win=GraphWin("my window",900,700)
        win.setBackground("orange")

        cir=Circle(Point(450,350),150)
        cir.setOutline(color_rgb(0,225,225))
        cir.setFill("orange")
        cir.setWidth(5)
        cir.draw(win)
        time.sleep(1.5)
        poly=Polygon(Point(371,271),
                     Point(380,271),
                     Point(300,200),
                     Point(350,254),
                     Point(460,448))
        poly.setFill(color_rgb(255,0,255))
        poly.draw(win)
        time.sleep(1.5)
        txt=Text(Point(450,350),"vedantu")
        txt.setTextColor("white")
        txt.draw(win)
        txt1=Text(Point(250,600),"submitted by saloni and harshita")
        txt1.setSize(15)
        txt1.draw(win)
        pol=Polygon(Point(460,448),
                    Point(500,300),
                    Point(515,350))
        
        pol.setFill(color_rgb(255,0,255))
        pol.draw(win)
      



        def buttons():
            left = Rectangle(Point(480, 51), Point(580, 85))  # points are ordered ll, ur
            right = Rectangle(Point(601, 51), Point(700, 85))
            button=Rectangle(Point(850, 670), Point(890, 690))
            print(type(right))
            left.setFill("yellow")
            right.setFill("yellow")
            button.setFill("yellow")
            left.draw(win)
            right.draw(win)
            button.draw(win)
            
            text = Text(Point(524,70), "sign in")
            text.draw(win)
            tex=Text (Point(650,70),"sign up")
            tex.draw(win)
            text1= Text(Point(870,680), "exit")
            text1.draw(win)
            return left, right,button
        def inside(point, rectangle):
            """ Is point inside rectangle? """

            ll = rectangle.getP1()  # assume p1 is ll (lower left)
            ur = rectangle.getP2()  # assume p2 is ur (upper right)

            return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
            

       

        left, right,button = buttons()


        #win 2
        while True:
            clickPoint = win.getMouse()

            if clickPoint is None:  # so we can substitute checkMouse() for getMouse()
                pass
            elif inside(clickPoint, button):
                win.close()
            elif inside(clickPoint, left):
                
                win.close()
                def func4():
                    screen=GraphWin("sign in",700,700)
                
                    screen.setBackground("yellow")
                    

                   
                
                    head=Text(Point(300,20),"sign in")
                    head.draw(screen)
            
                    username=Text(Point(40,70),"username*")
                    password=Text(Point(40,140),"Password* ")
                    username.draw(screen)
                    password.draw(screen)
                  
                    username_entry=Entry(Point(150,100),width="25")
                    password_entry=Entry(Point(150,180),width="25",)
                    username_entry.draw(screen)
                    password_entry.draw(screen)
                    username_entry.setFill("white")
                    password_entry.setFill("white")
                    def error():
                        txt1=Text(Point(380,460),"entry required")
                        txt1.setFill("red")
                        txt1.draw(screen)
                        
                    
                    tex=Text(Point(120,200),"*enter valid password")
                    tex.setFill("red")
                    tex.draw(screen)
                    def error1():
                        txt1=Text(Point(380,460),"invalid username")
                        txt1.setFill("red")
                        txt1.draw(screen)
                    def error2():
                        txt1=Text(Point(380,460),"invalid password")
                        txt1.setFill("red")
                        txt1.draw(screen)
                    
                   
                    
                    def buttons():
                        left2 = Rectangle(Point(200, 400), Point(500, 440))  # points are ordered ll, ur

                        button= Rectangle(Point(650, 670), Point(690, 690))
                        left2.setFill("orange")
                        button.setFill("orange")
                        left2.draw(screen)
                        button.draw(screen)
                        text = Text(Point(340, 420), "sign in")
                        text.draw(screen)
                        text1 = Text(Point(670, 680), "back")
                        text1.draw(screen)
                        return left2,button
                    def inside(point, rectangle):
                        """ Is point inside rectangle? """

                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                        ur = rectangle.getP2()

                        return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                       
                    
                   
                    left2,button = buttons()

                    
                    while True:
                        
                        clickPoint = screen.getMouse()
                        
                        if clickPoint is None:  # so we can substitute checkMouse() for getMouse()
                            pass
                        elif inside(clickPoint, button):
                            screen.close()
                            func5()
                            
                        
                        elif inside(clickPoint, left2):
                            
                            b=username_entry.getText()
                            a=password_entry.getText()
                            
                                
                            
                                
                                    
                            for i in d2:
                                if a=="" or b=="" :
                                    error()
                                
                                elif i!=b :
                                    error1()
                                elif d2[i]!=a:
                                    error2()
                                
                                else:
                                    screen.close()
                                    def func():
                                        
                                        win1=GraphWin("vedantu:learning environment",900,750)
                                    
                                        win1.setBackground("white")
                                        head=Text(Point(150,100),"vedantu")
                                        head.setFill("white")
                                        head.setSize(36)
                                        head.setFace("courier")
                                        text=Text(Point(180,430),"""mathematics|conic sections|
                              today,6:45""")
                                        text.draw(win1)
                                        text1=Text(Point(400,430),"""physics|waves|
                              today,5:00""")
                                        text1.draw(win1)
                                        img3=Image(Point(160,310),"img23.png")
                                        img3.draw(win1)
                                        img3=Image(Point(460,310),"img25.png")
                                        img3.draw(win1)
                                        txt=Text(Point(140,180),"upcoming classes")
                                        txt.setSize(17)
                                        txt.draw(win1)
                                        rect=Rectangle(Point(30,200),Point(300,410))
                                        rect.draw(win1)
                                        rect=Rectangle(Point(310,200),Point(580,410))
                                        rect.draw(win1)
                                        
                                        rect=Rectangle(Point(0,0),Point(900,150))
                                        rect.setFill("orange")
                                        rect.draw(win1)
                                        head.draw(win1)
                                        rec=Rectangle(Point(780,190),Point(840,230))
                                        rec.draw(win1)
                                        rect1=Rectangle(Point(60,530),Point(240,730))
                                        rect1.draw(win1)
                                        rect2=Rectangle(Point(260,530),Point(440,730))
                                        rect2.draw(win1)
                                        rect3=Rectangle(Point(460,530),Point(640,730))
                                        rect3.draw(win1)
                                        img=Image(Point(150,610),"img20.png")
                                        img.draw(win1)
                                        img2=Image(Point(550,610),"img7.gif")
                                        img2.draw(win1)
                                        img2=Image(Point(350,610),"img11.png")
                                        img2.draw(win1)
                                        def buttons():
                                            button = Rectangle(Point(800,200), Point(820, 210))  # points are ordered ll, ur
                                            button1=Rectangle(Point(60,690),Point(240,730))
                                            button3=Rectangle(Point(460,690),Point(640,730))
                                            button2=Rectangle(Point(260,690),Point(440,730))
                                            button4=Rectangle(Point(850,720),Point(890,740))
                                            button3.setFill("yellow")
                                            button1.setFill("yellow")
                                            button.setFill("yellow")
                                            button2.setFill("yellow")
                                            button4.setFill("yellow")
                                    
                                            button2.draw(win1)
                                            button3.draw(win1)
                                            button.draw(win1)
                                            button1.draw(win1)
                                            button4.draw(win1)
                            
                                           
                                            txt=Text(Point(100,710),"ask doubt")
                                            txt.draw(win1)
                                            text = Text(Point(810, 220), "view all")
                                            text.setFill("blue")
                                            text.draw(win1)
                                            tx=Text(Point(320,710),"my assingment")
                                            tx.draw(win1)
                                            te=Text(Point(500,710),"""add
                                            micrcourse""")
                                            te.draw(win1)
                                            txt1=Text(Point(870,730),"back")
                                            txt1.draw(win1)
                                            return button,button1,button2,button3,button4
                                        def inside(point, rectangle):
                                            """ Is point inside rectangle? """

                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                            ur = rectangle.getP2()

                                            return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                                    
                        
                                        button,button1,button2,button3,button4 = buttons()

                                       
                                        while True:
                                            clickPoint1 = win1.getMouse()

                                            if clickPoint1 is None:  # so we can substitute checkMouse() for getMouse()
                                                pass
                                            elif inside(clickPoint1, button4):
                                                win1.close()
                                                func4()
                                                
                                            elif inside(clickPoint1, button):
                                                win1.close()
                                        
                                                win3=GraphWin("live interactive classes:shedule",900,750)
                                                win3.setBackground("white")
                                                text4=Text(Point(220,40),"live interactive classes")
                                                text4.setSize(30)
                                                text4.setFill("black")
                                                text4.draw(win3)
                                                text5=Text(Point(80,120),"shedule")
                                                text5.setSize(25)
                                                text5.draw(win3)
                                                ln=Line(Point(0,140),Point(900,140))
                                                ln.draw(win3)
                                                rect2=Rectangle(Point(50,320),Point(860,480))
                                                rect2.draw(win3)
                                                cir1=Circle(Point(150,380),25)
                                
                                                poly1=Polygon(Point(120,385),Point(115,430))
                                            
                                                txt2=Text(Point(710,380),"""physics
            5:00 pm""")
                                                txt2.setSize(30)
                                                txt2.draw(win3)
                                                img3=Image(Point(160,400),"img25.png")
                                                img3.draw(win3)
                                                poly2=Polygon(Point(180,385),Point(185,430))
                                            
                                                ln2=Line(Point(115,430),Point(185,430))
                                                ln2.draw(win3)
                                                rect3=Rectangle(Point(82,335),Point(220,470))
                                        
                                                text3=Text(Point(710,455),"day:mon,tue,fri")              
                                                text3.draw(win3)
                                                text3.setSize(15)
                                                text4=Text(Point(320,400),"""       by raghav pandey
                         (physics masterteacher)
                       
                                    15+teaching experience
                                qualified gate
                                        mentored 7000+ students for jee,neet""")
                                       
                                        
                                                text4.draw(win3)
                                       
                                        
                                                rect2=Rectangle(Point(50,146),Point(860,310))
                                                rect2.draw(win3)
                                                cir1=Circle(Point(150,206),25)
                                                
                                                poly1=Polygon(Point(120,211),Point(115,256))
                                            
                                                txt2=Text(Point(710,215),"""chemistry
            5:00 pm""")
                                                txt2.setSize(30)
                                                txt2.draw(win3)
                                                img3=Image(Point(160,228),"img24.png")
                                                img3.draw(win3)
                                                poly2=Polygon(Point(180,211),Point(185,256))
                                            
                                                ln2=Line(Point(115,256),Point(185,256))
                                            
                                                rect3=Rectangle(Point(82,161),Point(220,296))
                                        
                                                text3=Text(Point(710,289),"day:wed,thu,sat")              
                                                text3.draw(win3)
                                                text3.setSize(15)
                                                text4=Text(Point(320,230),"""       by alakh goyal
                         (chemistry masterteacher)
                       
                                    20+teaching experience
                                qualified gate
                                        mentored 10000+ students for jee,neet""")
                                       
                                        
                                                text4.draw(win3)
                                       
                                         
                                                rect2=Rectangle(Point(50,490),Point(860,640))
                                                rect2.draw(win3)
                                                img3=Image(Point(160,564),"img23.png")
                                                img3.draw(win3)
                                                cir1=Circle(Point(150,550),25)
                                                
                                                poly1=Polygon(Point(120,545),Point(115,595))
                                                
                                                txt2=Text(Point(710,549),"""mathametics
            6:45 pm""")
                                                txt2.setSize(30)
                                                txt2.draw(win3)
                                                poly2=Polygon(Point(180,545),Point(185,595))
                                            
                                                ln2=Line(Point(115,595),Point(185,595))
                                                
                                                rect3=Rectangle(Point(82,495),Point(220,630))
                                                
                                                text3=Text(Point(710,620),"day:mon,tue,thu")              
                                                text3.draw(win3)
                                                text3.setSize(15)
                                                text4=Text(Point(320,560),"""       by ria rathore
                         (mathematics masterteacher)
                       
                                    20+teaching experience
                                qualified jee
                                        mentored 5000+ students for jee""")
                                       
                                        
                                                text4.draw(win3)
                                                def buttons():
                                                  # points are ordered ll, ur
                                                   
                                                    button2=Rectangle(Point(850,720),Point(890,740))
                                    
                                                    
                                                    button2.setFill("yellow")
                                    
                                                    button2.draw(win3)
                                                    
                            

                                                    
                                                    text5=Text(Point(870,730),"back")
                                                    text5.draw(win3)
                                                    return button2
                                                def inside(point, rectangle):
                                                   """ Is point inside rectangle? """
                                                   ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                   ur = rectangle.getP2()

                                                   return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                                    
                        

                                                button2 = buttons()

                                                
                                        
                                                while True:
                                                    clickPoint1 = win3.getMouse()                         # so we can substitute checkMouse() for getMouse()
                                                    if clickPoint1 is None:
                                                        pass
                                                    
                                                    elif inside(clickPoint1,button2):
                                                        win3.close()
                                                        func()
                                                    
                                                    else:
                                                        pass
                                        
                                        
                                        
                                            elif inside(clickPoint1,button1):
                                                win1.close()
                                                win4=GraphWin("ask doubt",900,750)
                                                win4.setBackground("orange")
                                                text6=Text(Point(60,135),"physics")
                                                text7=Text(Point(60,375),"chemistry")
                                                text8=Text(Point(60,605),"mathematics")
                                                text6.draw(win4)
                                                text7.draw(win4)
                                                text8.draw(win4)
                                                phy=Entry(Point(370,135),width="60")
                                                che=Entry(Point(370,375),width="60")
                                                math=Entry(Point(370,605),width="60")
                                                phy.setFill("white")
                                                phy.draw(win4)
                                                che.setFill("white")
                                                che.draw(win4)
                                                math.setFill("white")
                                                math.draw(win4)
                                                def buttons():
                                                  # points are ordered ll, ur
                                                    button1=Rectangle(Point(770,120),Point(850,150))
                                                    button3=Rectangle(Point(770,360),Point(850,390))
                                                    button2=Rectangle(Point(770,590),Point(850,620))
                                                    button4=Rectangle(Point(850,720),Point(890,740))
                                                    button3.setFill("yellow")
                                                    button1.setFill("yellow")
                                                    button2.setFill("yellow")
                                                    button4.setFill("yellow")
                                    
                                                    button2.draw(win4)
                                                    button3.draw(win4)
                                                    button1.draw(win4)
                                                    button4.draw(win4)
                            

                                                    txt=Text(Point(800,135),"submit")
                                                    txt.draw(win4)
                                                    tx=Text(Point(800,375),"submit")
                                                    tx.draw(win4)
                                                    te=Text(Point(800,605),"submit")
                                                    te.draw(win4)
                                                    txt1=Text(Point(870,730),"back")
                                                    txt1.draw(win4)
                                                    return button1,button2,button3,button4
                                                def inside(point, rectangle):
                                                   """ Is point inside rectangle? """
                                                   ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                   ur = rectangle.getP2()

                                                   return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                                    
                        

                                                button1,button2,button3,button4 = buttons()

                                                text3=Text(Point(360,700),"*your doubt has been successfully submitted solution will be provided after some time")
                                                text3.setFill("red")
                                        
                                                while True:
                                                    clickPoint1 = win4.getMouse()                         # so we can substitute checkMouse() for getMouse()
                                                    if clickPoint1 is None:
                                                        text3.setText("")
                                                    elif inside(clickPoint1,button1):
                                                        text3.draw(win4)
                                                    elif inside(clickPoint1,button2):
                                                        text3.draw(win4)
                                                    elif inside(clickPoint1,button3):
                                                        text3.draw(win4)
                                                    elif inside(clickPoint1,button4):
                                                        win4.close()
                                                        func()
                                                    else:
                                                        pass
                                        
                                            elif inside(clickPoint1,button2):
                                                win1.close()
                                                def func3():
                                                    win24=GraphWin("assignment",750,700)
                                                    win24.setBackground("white")
                                                    txt=Text(Point(110,40),"available assignment")
                                                    txt.setSize(16)
                                                    txt.draw(win24)
                                                    rec2=Rectangle(Point(40,180),Point(660,280))
                                                    rec2.draw(win24)
                                                    rec3=Rectangle(Point(40,290),Point(660,390))
                                                    rec4=Rectangle(Point(40,400),Point(660,500))
                                                    rec3.draw(win24)
                                                    rec4.draw(win24)
                                                    txt1=Text(Point(80,210),"physics")
                                                    txt1.draw(win24)
                                                    txt2=Text(Point(160,250),"circular motion")
                                                    txt2.setSize(20)
                                                    txt2.draw(win24)
                                                    txt3=Text(Point(80,320),"chemistry")
                                                    txt3.draw(win24)
                                                    txt4=Text(Point(160,360),"thermodynamics")
                                                    txt4.setSize(20)
                                                    txt4.draw(win24)
                                                    txt5=Text(Point(100,430),"mathematics")
                                                    txt5.draw(win24)
                                                    txt6=Text(Point(160,470),"conic section")
                                                    txt6.setSize(20)
                                                    txt6.draw(win24)
                                                    def buttons():
                                                        # points are ordered ll, ur
                                                        button20=Rectangle(Point(550,230),Point(630,260))
                                                        button21=Rectangle(Point(550,340),Point(630,370))
                                                        button22=Rectangle(Point(550,450),Point(630,480))
                                                        button23=Rectangle(Point(700,660),Point(740,680))
                                                        button20.setFill("orange")
                                                        button21.setFill("orange")
                                                        button22.setFill("orange")
                                                        button23.setFill("orange")
                                        
                                                        button20.draw(win24)
                                                        button21.draw(win24)
                                                        button22.draw(win24)
                                                        button23.draw(win24)                   
                                

                                                        txt=Text(Point(595,245),"attempt")
                                                        txt.draw(win24)
                                                        tx=Text(Point(595,355),"attempt")
                                                        tx.draw(win24)
                                                        te=Text(Point(595,465),"attempt")
                                                        te.draw(win24)
                                                        txt1=Text(Point(720,670),"back")
                                                        txt1.draw(win24)
                                                        return button20,button21,button22,button23
                                                    def inside(point, rectangle):
                                                       """ Is point inside rectangle? """

                                                       ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                       ur = rectangle.getP2()

                                                       return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                                        
                            

                                                    button20,button21,button22,button23 = buttons()

                                                    text3=Text(Point(360,700),"")
                                                    text3.setFill("red")
                                            
                                                    while True:
                                                        clickPoint1 = win24.getMouse()                         # so we can substitute checkMouse() for getMouse()
                                                        if clickPoint1 is None:
                                                            pass
                                                        elif inside(clickPoint1,button23):
                                                            win24.close()
                                                            func()
                                                        elif inside(clickPoint1,button20):
                                                            win24.close()
                                                            
                                                            win25=GraphWin("assignment",750,700)
                                                            win25.setBackground("light blue")

                                                        
                                                            txt7=Text(Point(250,150),"1.a tacheometer is a device to measure:")
                                                            txt7.setSize(17)
                                                            txt7.draw(win25)
                                                            
                                                            def buttons():
                                                                button30 = Rectangle(Point(50, 250), Point(250, 280))  # points are ordered ll, ur
                                                                button31 = Rectangle(Point(380,250 ), Point(580, 280))
                                                                button32= Rectangle(Point(50, 350), Point(250, 380))
                                                                button33= Rectangle(Point(380, 350), Point(580, 380))
                                                                button34= Rectangle(Point(620,640), Point(680, 670))
                                                                button30.setFill("orange")
                                                                button31.setFill("orange")
                                                                button32.setFill("orange")
                                                                button33.setFill("orange")
                                                                button34.setFill("orange")
                                                                button30.draw(win25)
                                                                button31.draw(win25)
                                                                button32.draw(win25)
                                                                button33.draw(win25)
                                                                button34.draw(win25)
                        
                                                                text8 = Text(Point(150,265), "A)gravitational pull")
                                                                text8.setFill("black")
                                                                text8.draw(win25)
                                                                text9=Text (Point(480,265),"B)speed of rotation")
                                                                text9.draw(win25)
                                                                text10 = Text(Point(150,365), "C)surface tension")
                                                                text11 = Text(Point(480,365), "D)tension in a spring")
                                                                text12 = Text(Point(650,655), "next")
                                                                text10.draw(win25)
                                                                text11.draw(win25)
                                                                text12.draw(win25)
                                                
                                                                return button30, button31,button32,button33,button34
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                            button30,button31,button32,button33,button34 = buttons()

                                                            text30=Text(Point(170,670),"")
                                                            text30.draw(win25)
                   
                                                            while True:
                                                                clickPoint = win25.getMouse()

                                                                if clickPoint is None:
                                                                    pass
                                                                elif inside(clickPoint, button30):
                                                                    button30.setFill("red")
                                                                    button31.setFill("green")
                                                                elif inside(clickPoint,button31):
                                                                    button31.setFill("green")
                                                                    
                                                                elif inside(clickPoint,button32):
                                                                    button32.setFill("red")
                                                                    button31.setFill("green")
                                                                elif inside(clickPoint,button33):
                                                                    button33.setFill("red")
                                                                    button31.setFill("green")
                                                                    

                                                                elif inside(clickPoint,button34):
                                                                    win25.close()
                                                                    win26=GraphWin("assignment",750,700)
                                                                    win26.setBackground("light blue")
                                                                    text29=Text(Point(220,150),"""2. the ratio of angular speed of hours
                   hand and seconds hand of a clock is:""")
                                                                    text29.setSize(16)
                                                                    text29.draw(win26)
                                                                    def buttons():
                                                                        button25 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                        button26 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                        button27= Rectangle(Point(50, 450), Point(250, 480))
                                                                        button28= Rectangle(Point(380, 450), Point(580, 480))
                                                                        button29= Rectangle(Point(620,640), Point(680, 670))
                                                                        button25.setFill("orange")
                                                                        button26.setFill("orange")
                                                                        button27.setFill("orange")
                                                                        button28.setFill("orange")
                                                                        button29.setFill("orange")
                                                                        button25.draw(win26)
                                                                        button26.draw(win26)
                                                                        button27.draw(win26)
                                                                        button28.draw(win26)
                                                                        button29.draw(win26)
                        
                                                                        text8 = Text(Point(150,315), "A)1:1")
                                                                        text8.setFill("black")
                                                                        text8.draw(win26)
                                                                        text9=Text (Point(480,315),"B)1:60")
                                                                        text9.draw(win26)
                                                                        text10 = Text(Point(150,465), "C)1:720")
                                                                        text11 = Text(Point(480,465), "D)3600:1")
                                                                        text12 = Text(Point(650,655), "next")
                                                                        text10.draw(win26)
                                                                        text11.draw(win26)
                                                                        text12.draw(win26)
                                                
                                                                        return button25, button26,button27,button28,button29
                                                                    def inside(point, rectangle):
                                                                        """ Is point inside rectangle? """

                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                    button25,button26,button27,button28,button29 = buttons()

                                                                    text30=Text(Point(170,670),"")
                                                                    text30.draw(win26)
                   
                                                                    while True:
                                                                        clickPoint = win26.getMouse()

                                                                        if clickPoint is None:
                                                                            pass
                                                                        elif inside(clickPoint, button25):
                                                                             button25.setFill("red")
                                                                             button27.setFill("green")
                                                                        elif inside(clickPoint,button26):
                                                                             button31.setFill("red")
                                                                             button27.setFill("green")
                                                                        elif inside(clickPoint,button27):
                                                                             button27.setFill("green")
                                                                        elif inside(clickPoint,button28):
                                                                             button28.setFill("red")
                                                                             button27.setFill("green")
                                                                        elif inside(clickPoint,button29):
                                                                            win26.close()
                                                                            win27=GraphWin("assignment",750,700)
                                                                            win27.setBackground("light blue")
                                                                            text29=Text(Point(240,150),"""3.               the ratio of angular speed of minutes hand
                and hour hand of a watch is :""")
                                
                                                                            text29.setSize(16)
                                                                            text29.draw(win27)
                                                                            def buttons():
                                                                                button35 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                                button36 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                button37= Rectangle(Point(50, 450), Point(250, 480))
                                                                                button38= Rectangle(Point(380, 450), Point(580, 480))
                                                                                button39= Rectangle(Point(620,640), Point(680, 670))
                                                                                button35.setFill("orange")
                                                                                button36.setFill("orange")
                                                                                button37.setFill("orange")
                                                                                button38.setFill("orange")
                                                                                button39.setFill("orange")
                                                                                button35.draw(win27)
                                                                                button36.draw(win27)
                                                                                button37.draw(win27)
                                                                                button38.draw(win27)
                                                                                button39.draw(win27)
                            
                                                                                text8 = Text(Point(150,315), "A)1:12")
                                                                                text8.setFill("black")
                                                                                text8.draw(win27)
                                                                                text9=Text (Point(480,315),"B)6:1")
                                                                                text9.draw(win27)
                                                                                text10 = Text(Point(150,465), "C)12:1")
                                                                                text11 = Text(Point(480,465), "D)1:6")
                                                                                text12 = Text(Point(650,655), "next")
                                                                                text10.draw(win27)
                                                                                text11.draw(win27)
                                                                                text12.draw(win27)
                                                
                                                                                return button35, button36,button37,button38,button39
                                                                            def inside(point, rectangle):
                                                                                """ Is point inside rectangle? """

                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                            button35,button36,button37,button38,button39 = buttons()

                                                                            text30=Text(Point(170,670),"")
                                                                            text30.draw(win27)
                   
                                                                            while True:
                                                                                clickPoint = win27.getMouse()

                                                                                if clickPoint is None:
                                                                                    pass
                                                                                elif inside(clickPoint, button35):
                                                                                    button35.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button36):
                                                                                    button36.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button37):
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button38):
                                                                                    button38.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button39):
                                                                                    win27.close()
                                                                                    win28=GraphWin("assignment",750,700)
                                                                                    win28.setBackground("light blue")
                                                                                    text29=Text(Point(220,150),"""          4.when a body moves with a constant
                speed along a circle:""")
                                
                                                                                    text29.setSize(16)
                                                                                    text29.draw(win28)
                                                                                    def buttons():
                                                                                        button40 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                                        button41 = Rectangle(Point(330,300 ), Point(625, 330))
                                                                                        button42= Rectangle(Point(50, 450), Point(250, 480))
                                                                                        button43= Rectangle(Point(355, 450), Point(605, 480))
                                                                                        button44= Rectangle(Point(620,640), Point(680, 670))
                                                                                        button40.setFill("orange")
                                                                                        button41.setFill("orange")
                                                                                        button42.setFill("orange")
                                                                                        button43.setFill("orange")
                                                                                        button44.setFill("orange")
                                                                                        button40.draw(win28)
                                                                                        button41.draw(win28)
                                                                                        button42.draw(win28)
                                                                                        button43.draw(win28)
                                                                                        button44.draw(win28)
                            
                                                                                        text8 = Text(Point(150,315), "A)no work is done on it")
                                                                                        text8.setFill("black")
                                                                                        text8.draw(win28)
                                                                                        text9=Text (Point(480,315),"B)no accelarationis produced in the body")
                                                                                        text9.draw(win28)
                                                                                        text10 = Text(Point(150,465), "C)no force acts on the body")
                                                                                        text11 = Text(Point(480,465), "D)its velocity remains constant")
                                                                                        text12 = Text(Point(650,655), "next")
                                                                                        text10.draw(win28)
                                                                                        text11.draw(win28)
                                                                                        text12.draw(win28)
                                                
                                                                                        return button40, button41,button42,button43,button44
                                                                                    def inside(point, rectangle):
                                                                                        """ Is point inside rectangle? """

                                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                    button40,button41,button42,button43,button44 = buttons()

                                                                                    
                   
                                                                                    while True:
                                                                                        clickPoint = win28.getMouse()

                                                                                        if clickPoint is None:
                                                                                            pass
                                                                                        elif inside(clickPoint, button40):
                                                                                            button40.setFill("red")
                                                                                            button42.setFill("green")
                                                                                        elif inside(clickPoint,button41):
                                                                                            button41.setFill("red")
                                                                                            button42.setFill("green")
                                                                                        elif inside(clickPoint,button42):
                                                                                            button42.setFill("green")
                                                                                        elif inside(clickPoint,button43):
                                                                                            button43.setFill("red")
                                                                                            button42.setFill("green")
                                                                                        elif inside(clickPoint,button44):
                                                                                            win28.close()
                                                                                            win29=GraphWin("assignment",750,700)
                                                                                            win29.setBackground("light blue")
                                                                                            text29=Text(Point(310,150),"""5. a stone of mass 0.5 kg tied with a string of length 1 m is moving
                          in a circular path with a speed of 4m/s .The tension acting on the string in
                newton is :""")
                                
                                                                                            text29.setSize(16)
                                                                                            text29.draw(win29)
                                                                                            def buttons():
                                                                                                button45 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                                                button46 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                                button47= Rectangle(Point(50, 450), Point(250, 480))
                                                                                                button48= Rectangle(Point(380, 450), Point(580, 480))
                                                                                                button49= Rectangle(Point(620,640), Point(680, 670))
                                                                                                button45.setFill("orange")
                                                                                                button46.setFill("orange")
                                                                                                button47.setFill("orange")
                                                                                                button48.setFill("orange")
                                                                                                button49.setFill("orange")
                                                                                                button45.draw(win29)
                                                                                                button46.draw(win29)
                                                                                                button47.draw(win29)
                                                                                                button48.draw(win29)
                                                                                                button49.draw(win29)
                            
                                                                                                text8 = Text(Point(150,315), "A)2")
                                                                                                text8.setFill("black")
                                                                                                text8.draw(win29)
                                                                                                text9=Text (Point(480,315),"B)8")
                                                                                                text9.draw(win29)
                                                                                                text10 = Text(Point(150,465), "C)0.2")
                                                                                                text11 = Text(Point(480,465), "D)0.8")
                                                                                                text12 = Text(Point(650,655), "done")
                                                                                                text10.draw(win29)
                                                                                                text11.draw(win29)
                                                                                                text12.draw(win29)
                                                
                                                                                                return button45, button46,button47,button48,button49
                                                                                            def inside(point, rectangle):
                                                                                                """ Is point inside rectangle? """

                                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                            button45,button46,button47,button48,button49 = buttons()

                                                                                            text30=Text(Point(170,670),"")
                                                                                            text30.draw(win29)
                   
                                                                                            while True:
                                                                                                clickPoint = win29.getMouse()

                                                                                                if clickPoint is None:
                                                                                                    pass
                                                                                                elif inside(clickPoint, button45):
                                                                                                    button45.setFill("red")
                                                                                                    button46.setFill("green")
                                                                                                elif inside(clickPoint,button46):
                                                                                                    button46.setFill("green")        
                                                                                                elif inside(clickPoint,button47):
                                                                                                    button47.setFill("red")
                                                                                                    button46.setFill("green")
                                                                                                elif inside(clickPoint,button48):
                                                                                                    button48.setFill("red")
                                                                                                    button46.setFill("green")   
                                                                                                elif inside(clickPoint,button49):
                                                                                                    win29.close()
                                                                                                    func3()
                                                                        
                                                                        
                                                                                                else:
                                                                                                    pass
                                                                        
                                                                        
                                                                        
                                                                
                                                                    
                                                        elif inside(clickPoint1,button21):
                                                            win24.close()
                                                            
                                                            win30=GraphWin("assignment",750,700)
                                                            win30.setBackground("light blue")

                                                        
                                                            txt7=Text(Point(250,150),"which of these is not a state function")
                                                            txt7.setSize(17)
                                                            txt7.draw(win30)
                                                            
                                                            def buttons():
                                                                button30 = Rectangle(Point(50, 250), Point(250, 280))  # points are ordered ll, ur
                                                                button31 = Rectangle(Point(380,250 ), Point(580, 280))
                                                                button32= Rectangle(Point(50, 350), Point(250, 380))
                                                                button33= Rectangle(Point(380, 350), Point(580, 380))
                                                                button34= Rectangle(Point(620,640), Point(680, 670))
                                                                button30.setFill("orange")
                                                                button31.setFill("orange")
                                                                button32.setFill("orange")
                                                                button33.setFill("orange")
                                                                button34.setFill("orange")
                                                                button30.draw(win30)
                                                                button31.draw(win30)
                                                                button32.draw(win30)
                                                                button33.draw(win30)
                                                                button34.draw(win30)
                        
                                                                text8 = Text(Point(150,265), "A)heat")
                                                                text8.setFill("black")
                                                                text8.draw(win30)
                                                                text9=Text (Point(480,265),"B)internal energy")
                                                                text9.draw(win30)
                                                                text10 = Text(Point(150,365), "C)enthalpy")
                                                                text11 = Text(Point(480,365), "D)entropy")
                                                                text12 = Text(Point(650,655), "next")
                                                                text10.draw(win30)
                                                                text11.draw(win30)
                                                                text12.draw(win30)
                                                
                                                                return button30, button31,button32,button33,button34
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                            button30,button31,button32,button33,button34 = buttons()

                                                            text30=Text(Point(170,670),"")
                                                            text30.draw(win30)
                   
                                                            while True:
                                                                clickPoint = win30.getMouse()

                                                                if clickPoint is None:
                                                                    pass
                                                                elif inside(clickPoint, button30):
                                                                    button30.setFill("green")
                                                                    
                                                                elif inside(clickPoint,button31):
                                                                    button31.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                    
                                                                elif inside(clickPoint,button32):
                                                                    button32.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                    
                                                                elif inside(clickPoint,button33):
                                                                    button33.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                
                                                                    

                                                                if inside(clickPoint,button34):
                                                                    win30.close()
                                                                    win31=GraphWin("assignment",750,700)
                                                                    win31.setBackground("light blue")
                                                                    text29=Text(Point(220,150),"2. which of the following is not a state function:")
                                                                    text29.setSize(16)
                                                                    text29.draw(win31)
                                                                    def buttons():
                                                                        button25 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                        button26 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                        button27= Rectangle(Point(50, 450), Point(250, 480))
                                                                        button28= Rectangle(Point(380, 450), Point(580, 480))
                                                                        button29= Rectangle(Point(620,640), Point(680, 670))
                                                                        button25.setFill("orange")
                                                                        button26.setFill("orange")
                                                                        button27.setFill("orange")
                                                                        button28.setFill("orange")
                                                                        button29.setFill("orange")
                                                                        button25.draw(win31)
                                                                        button26.draw(win31)
                                                                        button27.draw(win31)
                                                                        button28.draw(win31)
                                                                        button29.draw(win31)
                        
                                                                        text8 = Text(Point(150,315), "A)temprature")
                                                                        text8.setFill("black")
                                                                        text8.draw(win31)
                                                                        text9=Text (Point(480,315),"B)entropy")
                                                                        text9.draw(win31)
                                                                        text10 = Text(Point(150,465), "C)enthalpy")
                                                                        text11 = Text(Point(480,465), "D)work")
                                                                        text12 = Text(Point(650,655), "next")
                                                                        text10.draw(win31)
                                                                        text11.draw(win31)
                                                                        text12.draw(win31)
                                                
                                                                        return button25, button26,button27,button28,button29
                                                                    def inside(point, rectangle):
                                                                        """ Is point inside rectangle? """

                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                    button25,button26,button27,button28,button29 = buttons()

                                                                    text30=Text(Point(170,670),"")
                                                                    text30.draw(win31)
                   
                                                                    while True:
                                                                        clickPoint = win31.getMouse()

                                                                        if clickPoint is None:
                                                                            pass
                                                                        elif inside(clickPoint, button25):
                                                                            button25.setFill("red")
                                                                            button26.setFill("green")
                                                                        elif inside(clickPoint,button26):
                                                                        
                                                                            button26.setFill("green")
                                                                        elif inside(clickPoint,button27):
                                                                            button27.setFill("red")
                                                                            button26.setFill("green")
                                                                        elif inside(clickPoint,button28):
                                                                            button28.setFill("red")
                                                                            button26.setFill("green")
                                                                        elif inside(clickPoint,button29):
                                                                            win31.close()
                                                                            win32=GraphWin("assignment",750,700)
                                                                            win32.setBackground("light blue")
                                                                            text29=Text(Point(240,150),"3.the temprature of the system decreases in an:")

                                
                                                                            text29.setSize(16)
                                                                            text29.draw(win32)
                                                                            def buttons():
                                                                                button35 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                                button36 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                button37= Rectangle(Point(50, 450), Point(250, 480))
                                                                                button38= Rectangle(Point(380, 450), Point(580, 480))
                                                                                button39= Rectangle(Point(620,640), Point(680, 670))
                                                                                button35.setFill("orange")
                                                                                button36.setFill("orange")
                                                                                button37.setFill("orange")
                                                                                button38.setFill("orange")
                                                                                button39.setFill("orange")
                                                                                button35.draw(win32)
                                                                                button36.draw(win32)
                                                                                button37.draw(win32)
                                                                                button38.draw(win32)
                                                                                button39.draw(win32)
                            
                                                                                text8 = Text(Point(150,315), "A)isothermal compression")
                                                                                text8.setFill("black")
                                                                                text8.draw(win32)
                                                                                text9=Text (Point(480,315),"B)isothermal expansion")
                                                                                text9.draw(win32)
                                                                                text10 = Text(Point(150,465), "C)adiabatic compression")
                                                                                text11 = Text(Point(480,465), "D)adibatic expansion")
                                                                                text12 = Text(Point(650,655), "next")
                                                                                text10.draw(win32)
                                                                                text11.draw(win32)
                                                                                text12.draw(win32)
                                                
                                                                                return button35, button36,button37,button38,button39
                                                                            def inside(point, rectangle):
                                                                                """ Is point inside rectangle? """

                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                            button35,button36,button37,button38,button39 = buttons()

                                                                            text30=Text(Point(170,670),"")
                                                                            text30.draw(win32)
                   
                                                                            while True:
                                                                                clickPoint = win32.getMouse()

                                                                                if clickPoint is None:
                                                                                    pass
                                                                                elif inside(clickPoint, button35):
                                                                                    button35.setFill("red")
                                                                                    button38.setFill("green")
                                                                                elif inside(clickPoint,button36):
                                                                                    button36.setFill("red")
                                                                                    button38.setFill("green")
                                                                                elif inside(clickPoint,button37):
                                                                                    button37.setFill("red")
                                                                                    button38.setFill("green")
                                                                                elif inside(clickPoint,button38):
                                                                                    button38.setFill("green")   
                                                                                elif inside(clickPoint,button39):
                                                                                    win32.close()
                                                                                    win33=GraphWin("assignment",750,700)
                                                                                    win33.setBackground("light blue")
                                                                                    text29=Text(Point(170,150),"""                             4.the statement "a heat engine always losses some of its
                heat energy to the surroundings".
                is an example of which law:""")
                                
                                                                                    text29.setSize(16)
                                                                                    text29.draw(win33)
                                                                                    def buttons():
                                                                                        button40 = Rectangle(Point(30, 300), Point(270, 330))  # points are ordered ll, ur
                                                                                        button41 = Rectangle(Point(330,300 ), Point(625, 330))
                                                                                        button42= Rectangle(Point(50, 450), Point(250, 480))
                                                                                        button43= Rectangle(Point(355, 450), Point(605, 480))
                                                                                        button44= Rectangle(Point(620,640), Point(680, 670))
                                                                                        button40.setFill("orange")
                                                                                        button41.setFill("orange")
                                                                                        button42.setFill("orange")
                                                                                        button43.setFill("orange")
                                                                                        button44.setFill("orange")
                                                                                        button40.draw(win33)
                                                                                        button41.draw(win33)
                                                                                        button42.draw(win33)
                                                                                        button43.draw(win33)
                                                                                        button44.draw(win33)
                            
                                                                                        text8 = Text(Point(150,315), "A)the law of corresponding states")
                                                                                        text8.setFill("black")
                                                                                        text8.draw(win33)
                                                                                        text9=Text (Point(480,315),"B)the zeroth law of thermodynamics")
                                                                                        text9.draw(win33)
                                                                                        text10 = Text(Point(150,465), "C)2nd law of thermodynamics")
                                                                                        text11 = Text(Point(480,465), "D)1st law of themodynamics")
                                                                                        text12 = Text(Point(650,655), "next")
                                                                                        text10.draw(win33)
                                                                                        text11.draw(win33)
                                                                                        text12.draw(win33)
                                                
                                                                                        return button40, button41,button42,button43,button44
                                                                                    def inside(point, rectangle):
                                                                                        """ Is point inside rectangle? """

                                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                    button40,button41,button42,button43,button44 = buttons()

                                                                                    text30=Text(Point(170,670),"")
                                                                                    text30.draw(win33)
                   
                                                                                    while True:
                                                                                        clickPoint = win33.getMouse()

                                                                                        if clickPoint is None:
                                                                                            pass
                                                                                        elif inside(clickPoint, button40):
                                                                                            button40.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button41):
                                                                                            button41.setFill("green")       
                                                                                        elif inside(clickPoint,button42):
                                                                                            button42.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button43):
                                                                                            button43.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button44):
                                                                                            win33.close()
                                                                                            win34=GraphWin("assignment",750,700)
                                                                                            win34.setBackground("light blue")
                                                                                            text29=Text(Point(200,150),"5.the entropy of the universe:")
                                                                                            text29.setSize(16)
                                                                                            text29.draw(win34)
                                                                                            def buttons():
                                                                                                button45 = Rectangle(Point(40, 300), Point(260, 330))  # points are ordered ll, ur
                                                                                                button46 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                                button47= Rectangle(Point(50, 450), Point(250, 480))
                                                                                                button48= Rectangle(Point(380, 450), Point(580, 480))
                                                                                                button49= Rectangle(Point(620,640), Point(680, 670))
                                                                                                button45.setFill("orange")
                                                                                                button46.setFill("orange")
                                                                                                button47.setFill("orange")
                                                                                                button48.setFill("orange")
                                                                                                button49.setFill("orange")
                                                                                                button45.draw(win34)
                                                                                                button46.draw(win34)
                                                                                                button47.draw(win34)
                                                                                                button48.draw(win34)
                                                                                                button49.draw(win34)
                            
                                                                                                text8 = Text(Point(150,315), "A)tends towards the maximum")
                                                                                                text8.setFill("black")
                                                                                                text8.draw(win34)
                                                                                                text9=Text (Point(480,315),"B)tends towards minimum")
                                                                                                text9.draw(win34)
                                                                                                text10 = Text(Point(150,465), "C)tends to zero")
                                                                                                text11 = Text(Point(480,465), "D)remains constant")
                                                                                                text12 = Text(Point(650,655), "done")
                                                                                                text10.draw(win34)
                                                                                                text11.draw(win34)
                                                                                                text12.draw(win34)
                                                
                                                                                                return button45, button46,button47,button48,button49
                                                                                            def inside(point, rectangle):
                                                                                                """ Is point inside rectangle? """

                                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                            button45,button46,button47,button48,button49 = buttons()

                                                                                            text30=Text(Point(170,670),"")
                                                                                            text30.draw(win34)
                   
                                                                                            while True:
                                                                                                clickPoint = win34.getMouse()

                                                                                                if clickPoint is None:
                                                                                                    pass
                                                                                                elif inside(clickPoint, button45):
                                                                                                     
                                                                                                      button45.setFill("green")
                                                                                                elif inside(clickPoint,button46):
                                                                                                     button46.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button47):
                                                                                                     button47.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button48):
                                                                                                     button48.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button49):
                                                                                                    win34.close()
                                                                                                    func3()
                                                                        
                                                                        
                                                                                                else:
                                                                                                    pass





                                                                

                                                                                                  
                                                        elif inside(clickPoint1,button22):
                                                            win24.close()
                                                            
                                                            win35=GraphWin("assignment",750,700)
                                                            win35.setBackground("light blue")

                                                        
                                                            txt7=Text(Point(250,150),"  1.the equation of diretrix of a parabola y^2 =12x is:")
                                                            txt7.setSize(15)
                                                            txt7.draw(win35)
                                                            
                                                            def buttons():
                                                                button30 = Rectangle(Point(50, 250), Point(250, 280))  # points are ordered ll, ur
                                                                button31 = Rectangle(Point(380,250 ), Point(580, 280))
                                                                button32= Rectangle(Point(50, 350), Point(250, 380))
                                                                button33= Rectangle(Point(380, 350), Point(580, 380))
                                                                button34= Rectangle(Point(620,640), Point(680, 670))
                                                                button30.setFill("orange")
                                                                button31.setFill("orange")
                                                                button32.setFill("orange")
                                                                button33.setFill("orange")
                                                                button34.setFill("orange")
                                                                button30.draw(win35)
                                                                button31.draw(win35)
                                                                button32.draw(win35)
                                                                button33.draw(win35)
                                                                button34.draw(win35)
                        
                                                                text8 = Text(Point(150,265), "A)x+3=0")
                                                                text8.setFill("black")
                                                                text8.draw(win35)
                                                                text9=Text (Point(480,265),"B)y+3=0")
                                                                text9.draw(win35)
                                                                text10 = Text(Point(150,365), "(C)x-3=0")
                                                                text11 = Text(Point(480,365), "D)y-3=0")
                                                                text12 = Text(Point(650,655), "next")
                                                                text10.draw(win35)
                                                                text11.draw(win35)
                                                                text12.draw(win35)
                                                
                                                                return button30, button31,button32,button33,button34
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                            button30,button31,button32,button33,button34 = buttons()

                                                            text30=Text(Point(170,670),"")
                                                            text30.draw(win35)
                   
                                                            while True:
                                                                clickPoint = win35.getMouse()

                                                                if clickPoint is None:
                                                                    pass
                                                                elif inside(clickPoint, button30):
                                                                    button30.setFill("green")
                                                                    
                                                                elif inside(clickPoint,button31):
                                                                    button31.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                    
                                                                elif inside(clickPoint,button32):
                                                                    button32.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                    
                                                                elif inside(clickPoint,button33):
                                                                    button33.setFill("red")
                                                                    button30.setFill("green")
                                                                    
                                                                
                                                                    

                                                                if inside(clickPoint,button34):
                                                                    win35.close()
                                                                    win36=GraphWin("assignment",750,700)
                                                                    win36.setBackground("light blue")
                                                                    text29=Text(Point(220,150),"""           2.if the latus rectum of an ellipse is half of its minor axis
                its eccentricity is:""")
                                                                    text29.setSize(15)
                                                                    text29.draw(win36)
                                                                    def buttons():
                                                                        button25 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                        button26 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                        button27= Rectangle(Point(50, 450), Point(250, 480))
                                                                        button28= Rectangle(Point(380, 450), Point(580, 480))
                                                                        button29= Rectangle(Point(620,640), Point(680, 670))
                                                                        button25.setFill("orange")
                                                                        button26.setFill("orange")
                                                                        button27.setFill("orange")
                                                                        button28.setFill("orange")
                                                                        button29.setFill("orange")
                                                                        button25.draw(win36)
                                                                        button26.draw(win36)
                                                                        button27.draw(win36)
                                                                        button28.draw(win36)
                                                                        button29.draw(win36)
                        
                                                                        text8 = Text(Point(150,315), "A)3/4")
                                                                        text8.setFill("black")
                                                                        text8.draw(win36)
                                                                        text9=Text (Point(480,315),"B)1/4")
                                                                        text9.draw(win36)
                                                                        text10 = Text(Point(150,465), "C)1/2")
                                                                        text11 = Text(Point(480,465), "D)root 3/2")
                                                                        text12 = Text(Point(650,655), "next")
                                                                        text10.draw(win36)
                                                                        text11.draw(win36)
                                                                        text12.draw(win36)
                                                
                                                                        return button25, button26,button27,button28,button29
                                                                    def inside(point, rectangle):
                                                                        """ Is point inside rectangle? """

                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                    button25,button26,button27,button28,button29 = buttons()

                                                                    
                   
                                                                    while True:
                                                                        clickPoint = win36.getMouse()

                                                                        if clickPoint is None:
                                                                            pass
                                                                        elif inside(clickPoint, button25):
                                                                            button25.setFill("red")
                                                                            button28.setFill("green")
                                                                        elif inside(clickPoint,button26):
                                                                        
                                                                            button26.setFill("red")
                                                                            button28.setFill("green")
                                                                            
                                                                        elif inside(clickPoint,button27):
                                                                            button27.setFill("red")
                                                                            button28.setFill("green")
                                                                        elif inside(clickPoint,button28):
                                                                            
                                                                            button28.setFill("green")
                                                                        elif inside(clickPoint,button29):
                                                                            win36.close()
                                                                            win37=GraphWin("assignment",750,700)
                                                                            win37.setBackground("light blue")
                                                                            text29=Text(Point(240,150),"        3.The curve represented by x=2(cost+sint)y=5(cost-sint)is::")

                                
                                                                            text29.setSize(15)
                                                                            text29.draw(win37)
                                                                            def buttons():
                                                                                button35 = Rectangle(Point(50, 300), Point(250, 330))  # points are ordered ll, ur
                                                                                button36 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                button37= Rectangle(Point(50, 450), Point(250, 480))
                                                                                button38= Rectangle(Point(380, 450), Point(580, 480))
                                                                                button39= Rectangle(Point(620,640), Point(680, 670))
                                                                                button35.setFill("orange")
                                                                                button36.setFill("orange")
                                                                                button37.setFill("orange")
                                                                                button38.setFill("orange")
                                                                                button39.setFill("orange")
                                                                                button35.draw(win37)
                                                                                button36.draw(win37)
                                                                                button37.draw(win37)
                                                                                button38.draw(win37)
                                                                                button39.draw(win37)
                            
                                                                                text8 = Text(Point(150,315), "A)a circle")
                                                                                text8.setFill("black")
                                                                                text8.draw(win37)
                                                                                text9=Text (Point(480,315),"B)a parabola")
                                                                                text9.draw(win37)
                                                                                text10 = Text(Point(150,465), "C)an ellipse")
                                                                                text11 = Text(Point(480,465), "D)a hyperbola")
                                                                                text12 = Text(Point(650,655), "next")
                                                                                text10.draw(win37)
                                                                                text11.draw(win37)
                                                                                text12.draw(win37)
                                                
                                                                                return button35, button36,button37,button38,button39
                                                                            def inside(point, rectangle):
                                                                                """ Is point inside rectangle? """

                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                            button35,button36,button37,button38,button39 = buttons()

                                                                            
                   
                                                                            while True:
                                                                                clickPoint = win37.getMouse()

                                                                                if clickPoint is None:
                                                                                    pass
                                                                                elif inside(clickPoint, button35):
                                                                                    button35.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button36):
                                                                                    button36.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button37):
                                                                                    button37.setFill("green")
                                                                                    
                                                                                elif inside(clickPoint,button38):
                                                                                    button38.setFill("red")
                                                                                    button37.setFill("green")
                                                                                elif inside(clickPoint,button39):
                                                                                    win37.close()
                                                                                    win38=GraphWin("assignment",750,700)
                                                                                    win38.setBackground("light blue")
                                                                                    text29=Text(Point(230,150),"""4.vert,focus,latus rectum,length of latus rectum and
                equation of diretrix of the parabola y^2=4x+4y are""")
                                
                                                                                    text29.setSize(15)
                                                                                    text29.draw(win38)
                                                                                    def buttons():
                                                                                        button40 = Rectangle(Point(30, 300), Point(270, 330))  # points are ordered ll, ur
                                                                                        button41 = Rectangle(Point(330,300 ), Point(625, 330))
                                                                                        button42= Rectangle(Point(50, 450), Point(250, 480))
                                                                                        button43= Rectangle(Point(355, 450), Point(605, 480))
                                                                                        button44= Rectangle(Point(620,640), Point(680, 670))
                                                                                        button40.setFill("orange")
                                                                                        button41.setFill("orange")
                                                                                        button42.setFill("orange")
                                                                                        button43.setFill("orange")
                                                                                        button44.setFill("orange")
                                                                                        button40.draw(win38)
                                                                                        button41.draw(win38)
                                                                                        button42.draw(win38)
                                                                                        button43.draw(win38)
                                                                                        button44.draw(win38)
                            
                                                                                        text8 = Text(Point(150,315), "A)(1,2),(0,2),y=0,x=-2")
                                                                                        text8.setFill("black")
                                                                                        text8.draw(win38)
                                                                                        text9=Text (Point(480,315),"B)(-1,2),(1,2),x=0,x=-2")
                                                                                        text9.draw(win38)
                                                                                        text10 = Text(Point(150,465), "C)(-1,2),(1,2),x=0,4,x=2")
                                                                                        text11 = Text(Point(480,465), "D)(-1,2),(0,2),y=0,2,y=-2")
                                                                                        text12 = Text(Point(650,655), "next")
                                                                                        text10.draw(win38)
                                                                                        text11.draw(win38)
                                                                                        text12.draw(win38)
                                                
                                                                                        return button40, button41,button42,button43,button44
                                                                                    def inside(point, rectangle):
                                                                                        """ Is point inside rectangle? """

                                                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                    button40,button41,button42,button43,button44 = buttons()

                                                                                   
                   
                                                                                    while True:
                                                                                        clickPoint = win38.getMouse()

                                                                                        if clickPoint is None:
                                                                                            pass
                                                                                        elif inside(clickPoint, button40):
                                                                                            button40.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button41):
                                                                                            button41.setFill("green")       
                                                                                        elif inside(clickPoint,button42):
                                                                                            button42.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button43):
                                                                                            button43.setFill("red")
                                                                                            button41.setFill("green")
                                                                                        elif inside(clickPoint,button44):
                                                                                            win38.close()
                                                                                            win39=GraphWin("assignment",750,700)
                                                                                            win39.setBackground("light blue")
                                                                                            text29=Text(Point(260,150),"""          5.the eccentricity of the conjugate hyperbola of the
                hyperbola x^2-3y^2=1 is:""")
                                                                                            text29.setSize(15)
                                                                                            text29.draw(win39)
                                                                                            def buttons():
                                                                                                button45 = Rectangle(Point(40, 300), Point(260, 330))  # points are ordered ll, ur
                                                                                                button46 = Rectangle(Point(380,300 ), Point(580, 330))
                                                                                                button47= Rectangle(Point(50, 450), Point(250, 480))
                                                                                                button48= Rectangle(Point(380, 450), Point(580, 480))
                                                                                                button49= Rectangle(Point(620,640), Point(680, 670))
                                                                                                button45.setFill("orange")
                                                                                                button46.setFill("orange")
                                                                                                button47.setFill("orange")
                                                                                                button48.setFill("orange")
                                                                                                button49.setFill("orange")
                                                                                                button45.draw(win39)
                                                                                                button46.draw(win39)
                                                                                                button47.draw(win39)
                                                                                                button48.draw(win39)
                                                                                                button49.draw(win39)
                            
                                                                                                text8 = Text(Point(150,315), "A)2")
                                                                                                text8.setFill("black")
                                                                                                text8.draw(win39)
                                                                                                text9=Text (Point(480,315),"B)2/root3")
                                                                                                text9.draw(win39)
                                                                                                text10 = Text(Point(150,465), "C)4")
                                                                                                text11 = Text(Point(480,465), "D)4/3")
                                                                                                text12 = Text(Point(650,655), "done")
                                                                                                text10.draw(win39)
                                                                                                text11.draw(win39)
                                                                                                text12.draw(win39)
                                                
                                                                                                return button45, button46,button47,button48,button49
                                                                                            def inside(point, rectangle):
                                                                                                """ Is point inside rectangle? """

                                                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                                                ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                                                                return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                                                            button45,button46,button47,button48,button49 = buttons()

                                                                                            
                   
                                                                                            while True:
                                                                                                clickPoint = win39.getMouse()

                                                                                                if clickPoint is None:
                                                                                                    pass
                                                                                                elif inside(clickPoint, button45):
                                                                                                     
                                                                                                      button45.setFill("green")
                                                                                                elif inside(clickPoint,button46):
                                                                                                     button46.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button47):
                                                                                                     button47.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button48):
                                                                                                     button48.setFill("red")
                                                                                                     button45.setFill("green")
                                                                                                elif inside(clickPoint,button49):
                                                                                                     win39.close()
                                                                                                     func3()
                                                                        
                                                                                                else:
                                                                                                    pass
                                                func3()                                                                                                      
                                                                                                    
                                                   

                                                                        
                                                    
                                            elif inside(clickPoint1,button3):
                                                win1.close()
                                                def func2():
                                                    win13=GraphWin("add microcourses",900,750)
                                                    win13.setBackground("white")
                                                    text1=Text(Point(220,40),"avaliable microcourses")
                                                    text1.setSize(30)
                                                    text1.draw(win13)
                                            
                                                   
                                                    rect1=Rectangle(Point(50,100),Point(860,200))
                                                    rect1.draw(win13)
                                                    rect2=Rectangle(Point(50,210),Point(860,310))
                                                    rect3=Rectangle(Point(50,320),Point(860,420))
                                                    rect4=Rectangle(Point(50,430),Point(860,530))
                                                    rect5=Rectangle(Point(50,540),Point(860,640))
                                                    rect1.setFill("yellow")
                                                    rect2.setFill("yellow")
                                                    rect3.setFill("yellow")
                                                    rect4.setFill("yellow")
                                                    rect5.setFill("yellow")
                                            
                                                    rect2.draw(win13)
                                                    rect3.draw(win13)
                                                    rect4.draw(win13)
                                                    rect5.draw(win13)
                                                    text6=Text(Point(104,130),"physics")
                                                    text6.setSize(12)
                                                    text6.draw(win13)
                                                    text7=Text(Point(200,180),"motion in a straight line")
                                                    text7.setSize(19)
                                                    text7.draw(win13)
                                            
                                            
                                           
                                            
                                           
                                                    text5=Text(Point(110,240),"chemistry")
                                                    text5.setSize(12)
                                                    text5.draw(win13)
                                                    text8=Text(Point(185,285),"chemical bonding")
                                                    text8.setSize(19)
                                                    text8.draw(win13)
                                                    text9=Text(Point(160,400),"hydrocarbons")
                                                    text9.setSize(19)
                                                    text9.draw(win13)
                                                    text10=Text(Point(104,350),"chemistry")
                                                    text10.setSize(12)
                                                    text10.draw(win13)
                                                    text11=Text(Point(180,510),"linear inequalities")
                                                    text11.setSize(19)
                                                    text11.draw(win13)
                                                    text12=Text(Point(120,460),"mathematics")
                                                    text12.setSize(12)
                                                    text12.draw(win13)
                                                    text11=Text(Point(150,620),"straight lines")
                                                    text11.setSize(19)
                                                    text11.draw(win13)
                                                    text12=Text(Point(120,570),"mathematics")
                                                    text12.setSize(12)
                                                    text12.draw(win13)
                                                    def buttons():
                                                        button6 = Rectangle(Point(700, 130), Point(820, 170))  # points are ordered ll, ur
                                                        button7 = Rectangle(Point(700,240 ), Point(820, 280))
                                                        button8= Rectangle(Point(700, 350), Point(820, 390))
                                                        button9= Rectangle(Point(700, 460), Point(820, 500))
                                                        button10= Rectangle(Point(700, 570), Point(820, 610))
                                                        button11= Rectangle(Point(780, 670), Point(820, 690))
                                                        button6.setFill("orange")
                                                        button7.setFill("orange")
                                                        button8.setFill("orange")
                                                        button9.setFill("orange")
                                                        button10.setFill("orange")
                                                        button11.setFill("orange")
                                                        button6.draw(win13)
                                                        button7.draw(win13)
                                                        button8.draw(win13)
                                                        button9.draw(win13)
                                                        button10.draw(win13)
                                                        button11.draw(win13)
                        
                                                        text8 = Text(Point(750,150), "view details")
                                                        text8.setFill("black")
                                                        text8.draw(win13)
                                                        text9=Text (Point(750,260),"view details")
                                                        text9.draw(win13)
                                                        text10 = Text(Point(750,370), "view details")
                                                        text11 = Text(Point(750,480), "view details")
                                                        text12 = Text(Point(750,590), "view details")
                                                        text13 = Text(Point(800,680), "back")
                                                        text10.draw(win13)
                                                        text11.draw(win13)
                                                        text12.draw(win13)
                                                        text13.draw(win13)
                                                
                                                        return button6, button7,button8,button9,button10,button11
                                                    def inside(point, rectangle):
                                                        """ Is point inside rectangle? """

                                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                        ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                        return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                    button6,button7,button8,button9,button10,button11 = buttons()

                                            
                   
                                                    while True:
                                                        clickPoint = win13.getMouse()

                                                        if clickPoint is None:
                                                            pass
                                                        elif inside(clickPoint,button11):
                                                            win13.close()
                                                            func()
                                                        elif inside(clickPoint, button6):
                                                            win13.close()
                                                            win14=GraphWin("add course",750,730)
                                                            win14.setBackground("white")
                                                            rect6=Rectangle(Point(0,0),Point(750,100))
                                                            rect6.setFill("orange")
                                                            rect6.draw(win14)
                                                            text13=Text(Point(140,150),"16 july 2023-26 july 2023")
                                                            text13.setSize(16)
                                                            text13.draw(win14)
                                                            text14=Text(Point(98,200)," classes          timing")
                                                            text14.setSize(16)
                                                            text14.draw(win14)
                                                            text15=Text(Point(98,230),"            16 july 2023           5:00pm-6:30pm")
                                                            text15.draw(win14)
                                                            text16=Text(Point(98,255),"            18 july 2023           5:30pm-7:00pm")
                                                            text16.draw(win14)
                                                            text17=Text(Point(98,280),"            20 july 2023           5:00pm-6:30pm")
                                                            text18=Text(Point(98,305),"            23 july 2023           6:00pm-7:30pm")
                                                            text19=Text(Point(98,330),"            16 july 2023           5:30pm-7:00pm")
                                                            text17.draw(win14)
                                                            text18.draw(win14)
                                                            text19.draw(win14)
                                                            rect=Rectangle(Point(260,130),Point(360,150))
                                                            rect.setFill("green")
                                                            rect.draw(win14)
                                                            text20=Text(Point(295,140),"upcoming")
                                                            text20.setFill("white")
                                                            text20.setSize(10)
                                                            text20.draw(win14)
                                                            text21=Text(Point(150,500),"""tutor:
                        raghav patel""")
                                                            text21.setSize(15)
                                                            text21.draw(win14)
                                                            def buttons():
                                                                but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                                but1=Rectangle(Point(700, 700), Point(740, 720))
                                 
                                                                but.setFill("orange")
                                                                but1.setFill("orange")
                                                                but.draw(win14)
                                                                but1.draw(win14)
                                                                text22 = Text(Point(340, 655), "enrol")
                                                                text22.draw(win14)
                                                                text24 = Text(Point(720, 710), "back")
                                                                text24.draw(win14)
                                                                return but,but1
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()

                                                                return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                            but,but1 = buttons()

                                                            text23=Text(Point(275,700),"")
                                                    
                                                            text23.draw(win14)
                                                            while True:
                                                                clickPoint4 = win14.getMouse()

                                                                if clickPoint4 is None:
                                                                    text23.setText("")
                                                                elif inside(clickPoint4,but):
                                                                    text23.setText("successfully enrolled!")
                                                                elif inside(clickPoint4,but1):
                                                                    win14.close()
                                                                    func2()
                                                                else:
                                                                    pass
                                                        elif inside(clickPoint, button7):
                                                            win13.close()
                                                            win15=GraphWin("add course",750,730)
                                                            win15.setBackground("white")
                                                            rect6=Rectangle(Point(0,0),Point(750,100))
                                                            rect6.setFill("orange")
                                                            rect6.draw(win15)
                                                            text13=Text(Point(140,150),"12 feb 2023-19 feb 2023")
                                                            text13.setSize(16)
                                                            text13.draw(win15)
                                                            text14=Text(Point(98,200)," classes          timing")
                                                            text14.setSize(16)
                                                            text14.draw(win15)
                                                            text15=Text(Point(98,230),"            12 feb 2023           5:00pm-6:30pm")
                                                            text15.draw(win15)
                                                            text16=Text(Point(98,255),"            15 feb 2023           5:30pm-7:00pm")
                                                            text16.draw(win15)
                                                            text17=Text(Point(98,280),"            16 feb 2023           5:00pm-6:30pm")
                                                            text18=Text(Point(98,305),"            18 feb 2023           6:00pm-7:30pm")
                                                            text19=Text(Point(98,330),"            19 feb 2023           6:00pm-7:30pm")
                                                            text17.draw(win15)
                                                            text18.draw(win15)
                                                            text19.draw(win15)
                                                            rect=Rectangle(Point(260,130),Point(360,150))
                                                            rect.setFill("green")
                                                            rect.draw(win15)
                                                            text20=Text(Point(295,140),"upcoming")
                                                            text20.setFill("white")
                                                            text20.setSize(10)
                                                            text20.draw(win15)
                                                            text21=Text(Point(150,500),"""tutor:
                        manoj rathore""")
                                                            text21.setSize(15)
                                                            text21.draw(win15)
                                                            
                                                            def buttons():
                                                                but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                                but1=Rectangle(Point(700, 700), Point(740, 720))

                                 
                                                                but.setFill("orange")
                                                                but1.setFill("orange")
                                                                but.draw(win15)
                                                                but1.draw(win15)
                                                                text22 = Text(Point(340, 655), "enrol")
                                                                text22.draw(win15)
                                                                text24 = Text(Point(720, 710), "back")
                                                                text24.draw(win15)
                                                                return but,but1
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)

                                                                ur = rectangle.getP2()
                                                                return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                            but,but1 = buttons()

                                                            text23=Text(Point(275,700),"")
                                                    
                                                            text23.draw(win15)
                                                            while True:
                                                                clickPoint4 = win15.getMouse()

                                                                if clickPoint4 is None:
                                                                    text23.setText("")
                                                                elif inside(clickPoint4,but):
                                                                    text23.setText("successfully enrolled!")
                                                                elif inside(clickPoint4,but1):
                                                                    win15.close()
                                                                    func2()
                                                                else:
                                                                    pass
                                                        elif inside(clickPoint, button8):
                                                            win13.close()
                                                            win16=GraphWin("add course",750,730)
                                                            win16.setBackground("white")
                                                            rect6=Rectangle(Point(0,0),Point(750,100))
                                                            rect6.setFill("orange")
                                                            rect6.draw(win16)
                                                            text13=Text(Point(140,150),"28 march 2023-5 april 2023")
                                                            text13.setSize(16)
                                                            text13.draw(win16)
                                                            text14=Text(Point(98,200)," classes          timing")
                                                            text14.setSize(16)
                                                            text14.draw(win16)
                                                            text15=Text(Point(98,230),"                28 march 2023       4:00pm-5:30pm")
                                                            text15.draw(win16)
                                                            text16=Text(Point(98,255),"                31 march 2023       5:30pm-7:00pm")
                                                            text16.draw(win16)
                                                            text17=Text(Point(98,280),"               2 april 2023           5:00pm-6:30pm")
                                                            text18=Text(Point(98,305),"               4 april 2023           6:00pm-7:30pm")
                                                            text19=Text(Point(98,330),"               5 april 2023           6:00pm-7:30pm")
                                                            text17.draw(win16)
                                                            text18.draw(win16)
                                                            text19.draw(win16)
                                                            rect=Rectangle(Point(270,130),Point(370,150))
                                                            rect.setFill("green")
                                                            rect.draw(win16)
                                                            text20=Text(Point(305,140),"upcoming")
                                                            text20.setFill("white")
                                                            text20.setSize(10)
                                                            text20.draw(win16)
                                                            text21=Text(Point(150,500),"""tutor:
                        kiran rathore""")
                                                            text21.setSize(15)
                                                            text21.draw(win16)
                                                            def buttons():
                                                                but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                                but1=Rectangle(Point(700, 700), Point(740, 720))
                                 
                                                                but.setFill("orange")
                                                                but1.setFill("orange")
                                                                but.draw(win16)
                                                                but1.draw(win16)
                                                                text22 = Text(Point(340, 655), "enrol")
                                                                text22.draw(win16)
                                                                text24 = Text(Point(720, 710), "back")
                                                                text24.draw(win16)
                                                                return but,but1
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()

                                                                return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                            but,but1 = buttons()

                                                            text23=Text(Point(275,700),"")
                                                    
                                                            text23.draw(win16)
                                                            while True:
                                                                clickPoint4 = win16.getMouse()

                                                                if clickPoint4 is None:
                                                                    text23.setText("")
                                                                elif inside(clickPoint4,but):
                                                                    text23.setText("successfully enrolled!")
                                                                elif inside(clickPoint4,but1):
                                                                    win16.close()
                                                                    func2()
                                                                else:
                                                                    pass
                                                        elif inside(clickPoint, button9):
                                                            win13.close()
                                                            win17=GraphWin("add course",750,730)
                                                            win17.setBackground("white")
                                                            rect6=Rectangle(Point(0,0),Point(750,100))
                                                            rect6.setFill("orange")
                                                            rect6.draw(win17)
                                                            text13=Text(Point(140,150)," 18 march 2023-25 march 2023")
                                                            text13.setSize(16)
                                                            text13.draw(win17)
                                                            text14=Text(Point(98,200),"  classes             timing")
                                                            text14.setSize(16)
                                                            text14.draw(win17)
                                                            text15=Text(Point(98,230),"                 18 march 2023           5:45pm-7:15pm")
                                                            text15.draw(win17)
                                                            text16=Text(Point(98,255),"                 20 march 2023           5:30pm-7:00pm")
                                                            text16.draw(win17)
                                                            text17=Text(Point(98,280),"                 22 march 2023           5:00pm-6:30pm")
                                                            text18=Text(Point(98,305),"                 24 march 2023           6:00pm-7:30pm")
                                                            text19=Text(Point(98,330),"                 25 march 2023           6:00pm-7:30pm")
                                                            text17.draw(win17)
                                                            text18.draw(win17)
                                                            text19.draw(win17)
                                                            rect=Rectangle(Point(295,130),Point(360,150))
                                                            rect.setFill("green")
                                                            rect.draw(win17)
                                                            text20=Text(Point(325,140),"upcoming")
                                                            text20.setFill("white")
                                                            text20.setSize(10)
                                                            text20.draw(win17)
                                                            text21=Text(Point(150,500),"""tutor:
                        abhinav mathur""")
                                                            text21.setSize(15)
                                                            text21.draw(win17)
                                                            def buttons():
                                                                but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                                but1=Rectangle(Point(700, 700), Point(740, 720))
                                 

                                                                but.setFill("orange")
                                                                but1.setFill("orange")
                                                                
                                                                but.draw(win17)
                                                                but1.draw(win17)
                                                                text22 = Text(Point(340, 655), "enrol")
                                                                text22.draw(win17)
                                                                text24 = Text(Point(720, 710), "back")
                                                                text24.draw(win17)
                                                                
                                                                return but,but1
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """

                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()

                                                                return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                            but,but1 = buttons()

                                                            text23=Text(Point(275,700),"")
                                                    
                                                            text23.draw(win17)
                                                            while True:
                                                                clickPoint4 = win17.getMouse()

                                                                if clickPoint4 is None:
                                                                    text23.setText("")
                                                                elif inside(clickPoint4,but):
                                                                    text23.setText("successfully enrolled!")
                                                                elif inside(clickPoint4,but1):
                                                                    win17.close()
                                                                    func2()
                                                                else:
                                                                    pass
                                                        elif inside(clickPoint, button10):
                                                            win13.close()
                                                            win18=GraphWin("add course",750,730)
                                                            win18.setBackground("white")
                                                            rect6=Rectangle(Point(0,0),Point(750,100))
                                                            rect6.setFill("orange")
                                                            rect6.draw(win18)
                                                            text13=Text(Point(140,150),"   18 march 2023-25 march 2023")
                                                            text13.setSize(16)
                                                            text13.draw(win18)
                                                            text14=Text(Point(98,200),"  classes             timing")
                                                            text14.setSize(16)
                                                            text14.draw(win18)
                                                            text15=Text(Point(98,230),"                  18 march 2023           5:45pm-7:15pm")
                                                            text15.draw(win18)
                                                            text16=Text(Point(98,255),"                  20 march 2023           5:30pm-7:00pm")
                                                            text16.draw(win18)
                                                            text17=Text(Point(98,280),"                  22 march 2023           5:00pm-6:30pm")
                                                            text18=Text(Point(98,305),"                  24 march 2023           6:00pm-7:30pm")
                                                            text19=Text(Point(98,330),"                  25 march 2023           6:00pm-7:30pm")
                                                            text17.draw(win18)
                                                            text18.draw(win18)
                                                            text19.draw(win18)
                                                            rect=Rectangle(Point(295,130),Point(395,150))
                                                            rect.setFill("green")
                                                            rect.draw(win18)
                                                            text20=Text(Point(335,140),"upcoming")
                                                            text20.setFill("white")
                                                            text20.setSize(10)
                                                            text20.draw(win18)
                                                            text21=Text(Point(150,500),"""tutor:
                        ashok yadav""")
                                                            text21.setSize(15)
                                                            text21.draw(win18)
                                                            def buttons():
                                                                but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                                but1=Rectangle(Point(700, 700), Point(740, 720))
                                 
                                                                but.setFill("orange")
                                                                but1.setFill("orange")
                                                                but.draw(win18)
                                                                but1.draw(win18)
                                                                text22 = Text(Point(340, 655), "enrol")
                                                                text22.draw(win18)
                                                                text24 = Text(Point(720, 710), "back")
                                                                text24.draw(win18)
                                                                return but,but1
                                                            def inside(point, rectangle):
                                                                """ Is point inside rectangle? """
                                                        
                                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                                ur = rectangle.getP2()

                                                                return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                            but,but1 = buttons()
                                                            text23=Text(Point(275,700),"")
                                                    
                                                            text23.draw(win18)
                                                            while True:
                                                                clickPoint4 = win18.getMouse()

                                                                if clickPoint4 is None:
                                                                    text23.setText("")
                                                                elif inside(clickPoint4,but):
                                                                    text23.setText("successfully enrolled!")
                                                                elif inside(clickPoint4,but1):
                                                                    win18.close()
                                                                    func2()
                                                                else:
                                                                    pass            
                                                func2()                                
                                                    

                   
                
                                
                                            break
                                        else:
                                            pass
                                        
                                
                           
                                    func()               
                
                func4()           
                  



            elif inside(clickPoint, right):
                win.close()
                def func6():
                    screen1=GraphWin("signup",700,700)
                    screen1.setBackground("yellow")
                    heading=Text(Point(250,20),"sign up")
                    heading.draw(screen1)
                   
                    username=Text(Point(45,70),"Username* ",)
                    password=Text(Point(45,140),"Password* ",)
                    username.draw(screen1)
                    password.draw(screen1)

                   

                    username_entry=Entry(Point(150,100),width="30")
                    password_entry=Entry(Point(150,180),width="30")
                    username_entry.draw(screen1)
                    password_entry.draw(screen1)
                    password_entry.setFill("white")
                    username_entry.setFill("white")
                    tex=Text(Point(306,200),"*password should contain 3 uppercase & 3 lowercase chracter,3digit,1special character")
                    tex.setFill("red")
                    tex.draw(screen1)
                    confirmpassword=Text(Point(70,230),"Confirm Password* ",)
                    confirmpassword.draw(screen1)

                    confirmpassword_entry=Entry(Point(150,260),width=30)
                    confirmpassword_entry.setFill("white")
                    confirmpassword_entry.draw(screen1)
                    def error4():
                        txt1=Text(Point(380,460),"invalid password")
                        txt1.setFill("red")
                        txt1.draw(screen1)
                    def error5():
                        txt1=Text(Point(380,460),"already exist")
                        txt1.setFill("red")
                        txt1.draw(screen1)
                    def error6():
                        txt1=Text(Point(380,460),"entry required")
                        txt1.setFill("red")
                        txt1.draw(screen1)
                    def error7():
                        txt1=Text(Point(380,460),"password not match")
                        txt1.setFill("red")
                        txt1.draw(screen1)
                    def buttons():
                        left1 = Rectangle(Point(200, 400), Point(500, 440))  # points are ordered ll, ur
                        button=Rectangle(Point(650, 670), Point(690, 690))
                        
                        left1.setFill("orange")
                        button.setFill("orange")
                        left1.draw(screen1)
                        button.draw(screen1)
                        text = Text(Point(340, 420), "sign up")
                        text.draw(screen1)
                        text1 = Text(Point(670, 680), "back")
                        text1.draw(screen1)
                        return button,left1
          
                    def inside(point, rectangle):
                        """ Is point inside rectangle? """

                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                        ur = rectangle.getP2()

                        return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                       
                    
                    
                    button,left1 = buttons()

                    
                    while True:
                        clickPoint1 = screen1.getMouse()

                        if clickPoint1 is None:  # so we can substitute checkMouse() for getMouse()
                            pass
                        elif inside(clickPoint1, button):
                            screen1.close()
                            func5()
                            
                        elif inside(clickPoint1, left1):
                            
                            c=username_entry.getText()
                            d=password_entry.getText()
                            l=confirmpassword_entry.getText()
                            e=f=g=h=0
                            for i in d:
                                if i>"A" and i <"Z" :
                                    e=e+1
                                elif i>"a" and i<"z":
                                    f=f+1
                                elif i>"0" and i<"9":
                                    g=g+1
                                else:
                                    h=h+1
                            if e!=3 and f!=3 and g!=3 and h!=1:
                                error4()
                                
                            elif d in d2.values():
                                error5()
                            
                            elif c==""or d=="" or l=="":
                                error6()
                    
                            elif l!=d:
                                error7()
                        
                                
                                   
                            else:
                                d2[c]=d
                        
                                screen1.close()
                                def func7():

                                    win2=GraphWin("vedantu:learning environment",900,750)
                            
                                    win2.setBackground("white")
                        
                                    text=Text(Point(180,430),"""mathematics|conic sections|
                today,6:45""")
                                    text.draw(win2)
                                    text1=Text(Point(400,430),"""physics|waves|
                today,5:00""")
                                    text1.draw(win2)
                       
                    
                                    head=Text(Point(150,100),"vedantu")
                                    head.setFill("white")
                                    head.setSize(36)
                                    head.setFace("courier")
                                
                                    rect=Rectangle(Point(0,0),Point(900,150))
                                    rect.setFill("orange")
                                    rect.draw(win2)
                                    head.draw(win2)
                                    rec=Rectangle(Point(780,190),Point(840,230))
                                    rec.draw(win2)
                                    rect1=Rectangle(Point(60,530),Point(240,730))
                                    rect1.draw(win2)
                                    rect2=Rectangle(Point(260,530),Point(440,730))
                                    rect2.draw(win2)
                                    rect3=Rectangle(Point(460,530),Point(640,730))
                                    rect3.draw(win2)
                                    img=Image(Point(150,610),"img7.gif")
                                    img.draw(win2)
                                    img2=Image(Point(550,610),"img20.png")
                                    img2.draw(win2)
                                    img2=Image(Point(350,610),"img28.png")
                                    img2.draw(win2)
                                    img3=Image(Point(160,310),"img23.png")
                                    img3.draw(win2)
                                    img3=Image(Point(460,310),"img25.png")
                                    img3.draw(win2)
                                    txt=Text(Point(140,180),"upcoming classes")
                                    txt.setSize(17)
                                    txt.draw(win2)
                                    rect=Rectangle(Point(30,200),Point(300,410))
                                    rect.draw(win2)
                                    rect=Rectangle(Point(310,200),Point(580,410))
                                    rect.draw(win2)
                                    def buttons():
                                        button = Rectangle(Point(800,200), Point(830, 210))  # points are ordered ll, ur
                                        button1=Rectangle(Point(60,690),Point(240,730))
                                        button3=Rectangle(Point(460,690),Point(640,730))
                                        button2=Rectangle(Point(260,690),Point(440,730))
                                        button4=Rectangle(Point(850,720),Point(890,740))
                                        button3.setFill("yellow")
                                        button1.setFill("yellow")
                                        button.setFill("yellow")
                                        button2.setFill("yellow")
                                        button4.setFill("yellow")
                                    
                                        button2.draw(win2)
                                        button3.draw(win2)
                                        button.draw(win2)
                                        button1.draw(win2)
                                        button4.draw(win2)
                                 

                                        txt=Text(Point(125,710),"add micro courses")
                                        txt.draw(win2)
                                        text = Text(Point(810, 220), "view all")
                                        text.setFill("blue")
                                        text.draw(win2)
                                        tx=Text(Point(320,710),"""book a free
                        counselling session """) 
                                        tx.draw(win2)
                                        te=Text(Point(500,710),"""       know about long
                                        term baches""")                       
                                        te.draw(win2)
                                        txt1=Text(Point(870,730),"back")
                                        txt1.draw(win2)
                                        return button4, button,button1,button2,button3
                                    def inside(point, rectangle):
                                        """ Is point inside rectangle? """

                                        ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                        ur=rectangle.getP2()
                                   
                                        return ll.getX() < point.getX()<ur.getX() and ll.getY() < point.getY()<ur.getY()   
                            

                                    
                        
                                    button4,button,button1,button2,button3 = buttons()

                                    
                                    while True:
                                        clickPoint1 = win2.getMouse()

                                        if clickPoint1 is None:  # so we can substitute checkMouse() for getMouse()
                                            pass
                                        elif inside(clickPoint1, button4):
                                            win2.close()
                                            func6()
                                            
                                        elif inside(clickPoint1, button):
                                            win2.close()
                                            win3=GraphWin("free demo classes:shedule",900,750)
                                            win3.setBackground("white")
                                            text4=Text(Point(180,40),"free demo classes")
                                            text4.setSize(30)
                                            text4.setFill("black")
                                            text4.draw(win3)
                                            text5=Text(Point(80,120),"shedule")
                                            text5.setSize(25)
                                            text5.draw(win3)
                                            ln=Line(Point(0,140),Point(900,140))
                                            ln.draw(win3)
                                            rect2=Rectangle(Point(50,320),Point(860,480))
                                            rect2.draw(win3)
                                            img3=Image(Point(160,564),"img23.png")
                                            img3.draw(win3)
                                            
                                            txt2=Text(Point(710,380),"""physics
            5:00 pm""")
                                            txt2.setSize(30)
                                            txt2.draw(win3)
                                            
                                            
                                            text3=Text(Point(710,455),"day:mon,tue,fri")              
                                            text3.draw(win3)
                                            text3.setSize(15)
                                            text4=Text(Point(320,400),"""       by mayank pandey
                         (physics expert)
                       
                                    10+teaching experience
                                qualified gate
                                        mentored 1000+ students for jee,neet""")
                                       
                                        
                                            text4.draw(win3)
                                       
                                        
                                            rect2=Rectangle(Point(50,146),Point(860,310))
                                            rect2.draw(win3)
                                            
                                            
                                            
                                            txt2=Text(Point(710,215),"""chemistry
            5:00 pm""")
                                            txt2.setSize(30)
                                            txt2.draw(win3)
                                            img3=Image(Point(160,400),"img25.png")
                                            img3.draw(win3)
                                            
                                            
                                            
                                            text3=Text(Point(710,289),"day:wed,thu,sat")              
                                            text3.draw(win3)
                                            text3.setSize(15)
                                            text4=Text(Point(320,230),"""       by jai sharma
                         (chemistry expert)
                       
                                    12+teaching experience
                                qualified gate
                                        mentored 1800+ students for jee,neet""")
                                       
                                        
                                            text4.draw(win3)
                                       
                                         
                                            rect2=Rectangle(Point(50,490),Point(860,640))
                                            rect2.draw(win3)
                                            
                                            txt2=Text(Point(710,549),"""mathametics
            6:45 pm""")
                                            txt2.setSize(30)
                                            txt2.draw(win3)
                                            img3=Image(Point(160,228),"img24.png")
                                            img3.draw(win3)
                                            
                                            text3=Text(Point(710,620),"day:mon,tue,thu")              
                                            text3.draw(win3)
                                            text3.setSize(15)
                                            text4=Text(Point(320,560),"""       by jaya mehta
                         (mathematics expert)
                       
                                    12+teaching experience
                                qualified gate
                                        mentored 1800+ students for jee,neet""")
                                       
                                        
                                            text4.draw(win3)
                                            text5=Text(Point(350,700),"enjoy free demo classes for 15 days!")
                                            text5.setSize(15)
                                            text5.draw(win3)
                                            def buttons():
                                                but = Rectangle(Point(850, 720), Point(890, 740))  # points are ordered ll, ur

                             
                                                but.setFill("orange")
                                                but.draw(win3)
                                                text22 = Text(Point(870, 730), "back")
                                                text22.draw(win3)
                                                return but
                                            def inside(point, rectangle):
                                                """ Is point inside rectangle? """

                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                ur = rectangle.getP2()

                                                return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                   
                
               
                                            but = buttons()

                                            
                                            while True:
                                                clickPoint4 = win3.getMouse()

                                                if clickPoint4 is None:
                                                    pass
                                                elif inside(clickPoint4,but):
                                                    win3.close()
                                                    func7()
                                                    
                                                   
                                                else:
                                                    pass
                                            
                                       
                                        
                                        elif inside(clickPoint1,button1):
                                            def func8():
                                                win2.close()
                                                win6=GraphWin("add microcourses",900,750)
                                                win6.setBackground("white")
                                                text1=Text(Point(220,40),"avaliable microcourses")
                                                text1.setSize(30)
                                                text1.draw(win6)
                                            
                                            
                                                rect1=Rectangle(Point(50,100),Point(860,200))
                                                rect1.draw(win6)
                                                rect2=Rectangle(Point(50,210),Point(860,310))
                                                rect3=Rectangle(Point(50,320),Point(860,420))
                                                rect4=Rectangle(Point(50,430),Point(860,530))
                                                rect5=Rectangle(Point(50,540),Point(860,640))
                                                rect1.setFill("yellow")
                                                rect2.setFill("yellow")
                                                rect3.setFill("yellow")
                                                rect4.setFill("yellow")
                                                rect5.setFill("yellow")
                                            
                                                rect2.draw(win6)
                                                rect3.draw(win6)
                                                rect4.draw(win6)
                                                rect5.draw(win6)
                                                text6=Text(Point(104,130),"physics")
                                                text6.setSize(12)
                                                text6.draw(win6)
                                                text7=Text(Point(200,180),"motion in a straight line")
                                                text7.setSize(19)
                                                text7.draw(win6)
                                            
                                            
                                           
                                            
                                           
                                                text5=Text(Point(110,240),"chemistry")
                                                text5.setSize(12)
                                                text5.draw(win6)
                                                text8=Text(Point(185,285),"chemical bonding")
                                                text8.setSize(19)
                                                text8.draw(win6)
                                                text9=Text(Point(160,400),"hydrocarbons")
                                                text9.setSize(19)
                                                text9.draw(win6)
                                                text10=Text(Point(104,350),"chemistry")
                                                text10.setSize(12)
                                                text10.draw(win6)
                                                text11=Text(Point(180,510),"linear inequalities")
                                                text11.setSize(19)
                                                text11.draw(win6)
                                                text12=Text(Point(120,460),"mathematics")
                                                text12.setSize(12)
                                                text12.draw(win6)
                                                text11=Text(Point(150,620),"straight lines")
                                                text11.setSize(19)
                                                text11.draw(win6)
                                                text12=Text(Point(120,570),"mathematics")
                                                text12.setSize(12)
                                                text12.draw(win6)
                                                def buttons():
                                                    button6 = Rectangle(Point(700, 130), Point(820, 170))  # points are ordered ll, ur
                                                    button7 = Rectangle(Point(700,240 ), Point(820, 280))
                                                    button8= Rectangle(Point(700, 350), Point(820, 390))
                                                    button9= Rectangle(Point(700, 460), Point(820, 500))
                                                    button10= Rectangle(Point(700, 570), Point(820, 610))
                                                    button11= Rectangle(Point(850, 720), Point(890, 740))
                                                    
                                                    button6.setFill("orange")
                                                    button7.setFill("orange")
                                                    button8.setFill("orange")
                                                    button9.setFill("orange")
                                                    button10.setFill("orange")
                                                    button11.setFill("orange")
                                                    button6.draw(win6)
                                                    button7.draw(win6)
                                                    button8.draw(win6)
                                                    button9.draw(win6)
                                                    button10.draw(win6)
                                                    button11.draw(win6)
                        
                                                    text8 = Text(Point(750,150), "view details")
                                                    text8.setFill("black")
                                                    text8.draw(win6)
                                                    text9=Text (Point(750,260),"view details")
                                                    text9.draw(win6)
                                                    text10 = Text(Point(750,370), "view details")
                                                    text11 = Text(Point(750,480), "view details")
                                                    text12 = Text(Point(750,590), "view details")
                                                    text13=Text (Point(860,730),"back")
                                                    text13.draw(win6)
                                                    text10.draw(win6)
                                                    text11.draw(win6)
                                                    text12.draw(win6)
                                                
                                                    return button11,button6, button7,button8,button9,button10
                                                def inside(point, rectangle):
                                                    """ Is point inside rectangle? """

                                                    ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                    ur = rectangle.getP2()  # assume p2 is ur (upper right)

                                                    return ll.getX() < point.getX() < ur.getX() and ll.getY() < point.getY() < ur.getY()
                        

                   

                                                button11,button6,button7,button8,button9,button10 = buttons()

                                            
                   
                                                while True:
                                                    clickPoint = win6.getMouse()

                                                    if clickPoint is None:
                                                        pass
                                                    elif inside(clickPoint, button11):
                                                        win6.close()
                                                        func7()
                                                    elif inside(clickPoint, button6):
                                                        win6.close()
                                                        win7=GraphWin("add course",750,730)
                                                        win7.setBackground("white")
                                                        rect6=Rectangle(Point(0,0),Point(750,100))
                                                        rect6.setFill("orange")
                                                        rect6.draw(win7)
                                                        text13=Text(Point(140,150),"16 july 2023-26 july 2023")
                                                        text13.setSize(16)
                                                        text13.draw(win7)
                                                        text14=Text(Point(98,200)," classes          timing")
                                                        text14.setSize(16)
                                                        text14.draw(win7)
                                                        text15=Text(Point(98,230),"            16 july 2023           5:00pm-6:30pm")
                                                        text15.draw(win7)
                                                        text16=Text(Point(98,255),"            18 july 2023           5:30pm-7:00pm")
                                                        text16.draw(win7)
                                                        text17=Text(Point(98,280),"            20 july 2023           5:00pm-6:30pm")
                                                        text18=Text(Point(98,305),"            23 july 2023           6:00pm-7:30pm")
                                                        text19=Text(Point(98,330),"            16 july 2023           5:30pm-7:00pm")
                                                        text17.draw(win7)
                                                        text18.draw(win7)
                                                        text19.draw(win7)
                                                        rect=Rectangle(Point(260,130),Point(360,150))
                                                        rect.setFill("green")
                                                        rect.draw(win7)
                                                        text20=Text(Point(295,140),"upcoming")
                                                        text20.setFill("white")
                                                        text20.setSize(10)
                                                        text20.draw(win7)
                                                        text21=Text(Point(150,500),"""tutor:
                        raghav patel""")
                                                        text21.setSize(15)
                                                        text21.draw(win7)
                                                        def buttons():
                                                            but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                            but1= Rectangle(Point(700, 700), Point(740, 720))
                                 
                                                            but.setFill("orange")
                                                            but.draw(win7)
                                                            but1.setFill("orange")
                                                            but1.draw(win7)
                                                            text22 = Text(Point(340, 655), "enrol")
                                                            text22.draw(win7)
                                                            text23 = Text(Point(720, 710), "back")
                                                            text23.draw(win7)
                                                            return but1, but
                                                        def inside(point, rectangle):
                                                            """ Is point inside rectangle? """

                                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                            ur = rectangle.getP2()

                                                            return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                        but1,but = buttons()

                                                        text23=Text(Point(275,700),"")
                                                    
                                                        text23.draw(win7)
                                                        while True:
                                                            clickPoint4 = win7.getMouse()

                                                            if clickPoint4 is None:
                                                                text23.setText("")
                                                            elif inside(clickPoint4,but1):
                                                                win7.close()
                                                                func8()
                                                            elif inside(clickPoint4,but):
                                                                text23.setText("successfully enrolled!")
                                                            else:
                                                                pass
                                                    elif inside(clickPoint, button7):
                                                        win6.close()
                                                        win9=GraphWin("add course",750,730)
                                                        win9.setBackground("white")
                                                        rect6=Rectangle(Point(0,0),Point(750,100))
                                                        rect6.setFill("orange")
                                                        rect6.draw(win9)
                                                        text13=Text(Point(140,150),"12 feb 2023-19 feb 2023")
                                                        text13.setSize(16)
                                                        text13.draw(win9)
                                                        text14=Text(Point(98,200)," classes          timing")
                                                        text14.setSize(16)
                                                        text14.draw(win9)
                                                        text15=Text(Point(98,230),"            12 feb 2023           5:00pm-6:30pm")
                                                        text15.draw(win9)
                                                        text16=Text(Point(98,255),"            15 feb 2023           5:30pm-7:00pm")
                                                        text16.draw(win9)
                                                        text17=Text(Point(98,280),"            16 feb 2023           5:00pm-6:30pm")
                                                        text18=Text(Point(98,305),"            18 feb 2023           6:00pm-7:30pm")
                                                        text19=Text(Point(98,330),"            19 feb 2023           6:00pm-7:30pm")
                                                        text17.draw(win9)
                                                        text18.draw(win9)
                                                        text19.draw(win9)
                                                        rect=Rectangle(Point(260,130),Point(360,150))
                                                        rect.setFill("green")
                                                        rect.draw(win9)
                                                        text20=Text(Point(295,140),"upcoming")
                                                        text20.setFill("white")
                                                        text20.setSize(10)
                                                        text20.draw(win9)
                                                        text21=Text(Point(150,500),"""tutor:
                        manoj rathore""")
                                                        text21.setSize(15)
                                                        text21.draw(win9)
                                                        def buttons():
                                                            but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur

                                                            but1= Rectangle(Point(700, 700), Point(740, 720))
                                                            but.setFill("orange")
                                                            but1.setFill("orange")
                                                            but.draw(win9)
                                                            but1.draw(win9)
                                                            text22 = Text(Point(340, 655), "enrol")
                                                            text22.draw(win9)
                                                            text23 = Text(Point(720, 710), "back")
                                                            text23.draw(win9)
                                                            
                                                            return but1, but
                                                        def inside(point, rectangle):
                                                            """ Is point inside rectangle? """

                                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)

                                                            ur = rectangle.getP2()
                                                            return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                        but1,but = buttons()

                                                        text23=Text(Point(275,700),"")
                                                    
                                                        text23.draw(win9)
                                                        while True:
                                                            clickPoint4 = win9.getMouse()

                                                            if clickPoint4 is None:
                                                                pass
                                                            elif inside(clickPoint4,but1):
                                                                win9.close()
                                                                func8()
                                                            elif inside(clickPoint4,but):
                                                                text23.setText("successfully enrolled!")
                                                            else:
                                                                pass
                                                    elif inside(clickPoint, button8):
                                                        win6.close()
                                                        win10=GraphWin("add course",750,730)
                                                        win10.setBackground("white")
                                                        rect6=Rectangle(Point(0,0),Point(750,100))
                                                        rect6.setFill("orange")
                                                        rect6.draw(win10)
                                                        text13=Text(Point(140,150),"28 march 2023-5 april 2023")
                                                        text13.setSize(16)
                                                        text13.draw(win10)
                                                        text14=Text(Point(98,200)," classes          timing")
                                                        text14.setSize(16)
                                                        text14.draw(win10)
                                                        text15=Text(Point(98,230),"                  28 march 2023        4:00pm-5:30pm")
                                                        text15.draw(win10)
                                                        text16=Text(Point(98,255),"                  31 march 2023        5:30pm-7:00pm")
                                                        text16.draw(win10)
                                                        text17=Text(Point(98,280),"                2 april 2023             5:00pm-6:30pm")
                                                        text18=Text(Point(98,305),"                4 april 2023             6:00pm-7:30pm")
                                                        text19=Text(Point(98,330),"                5 april 2023             6:00pm-7:30pm")
                                                        text17.draw(win10)
                                                        text18.draw(win10)
                                                        text19.draw(win10)
                                                        rect=Rectangle(Point(270,130),Point(370,150))
                                                        rect.setFill("green")
                                                        rect.draw(win10)
                                                        text20=Text(Point(305,140),"upcoming")
                                                        text20.setFill("white")
                                                        text20.setSize(10)
                                                        text20.draw(win10)
                                                        text21=Text(Point(150,500),"""tutor:
                        kiran rathore""")
                                                        text21.setSize(15)
                                                        text21.draw(win10)
                                                        def buttons():
                                                            but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur

                                                            but1= Rectangle(Point(700, 700), Point(740, 720))
                                                            but.setFill("orange")
                                                            but1.setFill("orange")
                                                            but.draw(win10)
                                                            but1.draw(win10)
                                                            text22 = Text(Point(340, 655), "enrol")
                                                            text22.draw(win10)
                                                            text23 = Text(Point(720, 710), "back")
                                                            text23.draw(win10)
                                                            return but1, but
                                                        def inside(point, rectangle):
                                                            """ Is point inside rectangle? """

                                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                            ur = rectangle.getP2()

                                                            return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                        but1,but = buttons()

                                                        text23=Text(Point(275,700),"")
                                                        
                                                        text23.draw(win10)
                                                        while True:
                                                            clickPoint4 = win10.getMouse()

                                                            if clickPoint4 is None:
                                                                pass
                                                            elif inside(clickPoint4,but1):
                                                                win10.close()
                                                                func8()
                                                            elif inside(clickPoint4,but):
                                                                text23.setText("successfully enrolled!")
                                                            else:
                                                                pass
                                                    elif inside(clickPoint, button9):
                                                        win6.close()
                                                        win11=GraphWin("add course",750,730)
                                                        win11.setBackground("white")
                                                        rect6=Rectangle(Point(0,0),Point(750,100))
                                                        rect6.setFill("orange")
                                                        rect6.draw(win11)
                                                        text13=Text(Point(140,150),"  18 march 2023-25 march 2023")
                                                        text13.setSize(16)
                                                        text13.draw(win11)
                                                        text14=Text(Point(98,200),"  classes             timing")
                                                        text14.setSize(16)
                                                        text14.draw(win11)
                                                        text15=Text(Point(98,230),"                  18 march 2023           5:45pm-7:15pm")
                                                        text15.draw(win11)
                                                        text16=Text(Point(98,255),"                  20 march 2023           5:30pm-7:00pm")
                                                        text16.draw(win11)
                                                        text17=Text(Point(98,280),"                  22 march 2023           5:00pm-6:30pm")
                                                        text18=Text(Point(98,305),"                  24 march 2023           6:00pm-7:30pm")
                                                        text19=Text(Point(98,330),"                  25 march 2023           6:00pm-7:30pm")
                                                        text17.draw(win11)
                                                        text18.draw(win11)
                                                        text19.draw(win11)
                                                        rect=Rectangle(Point(295,130),Point(360,150))
                                                        rect.setFill("green")
                                                        rect.draw(win11)
                                                        text20=Text(Point(325,140),"upcoming")
                                                        text20.setFill("white")
                                                        text20.setSize(10)
                                                        text20.draw(win11)
                                                        text21=Text(Point(150,500),"""tutor:
                        abhinav mathur""")
                                                        text21.setSize(15)
                                                        text21.draw(win11)
                                                        def buttons():
                                                            but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur

                                                            but1= Rectangle(Point(700, 700), Point(740, 720))
                                                            but.setFill("orange")
                                                            but1.setFill("orange")
                                                            but.draw(win11)
                                                            but1.draw(win11)
                                                            text22 = Text(Point(340, 655), "enrol")
                                                            text22.draw(win11)
                                                            text23 = Text(Point(720, 710), "back")
                                                            text23.draw(win11)
                                                            return but1,but
                                                        def inside(point, rectangle):
                                                            """ Is point inside rectangle? """

                                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                            ur = rectangle.getP2()

                                                            return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                        but1, but = buttons()

                                                        text23=Text(Point(275,700),"")
                                                    
                                                        text23.draw(win11)
                                                        while True:
                                                            clickPoint4 = win11.getMouse()

                                                            if clickPoint4 is None:
                                                                pass
                                                            elif inside(clickPoint4,but1):
                                                                win11.close()
                                                                func8()
                                                            elif inside(clickPoint4,but):
                                                                text23.setText("successfully enrolled!")
                                                            else:
                                                                pass
                                                    elif inside(clickPoint, button10):
                                                        win6.close()
                                                        win12=GraphWin("add course",750,730)
                                                        win12.setBackground("white")
                                                        rect6=Rectangle(Point(0,0),Point(750,100))
                                                        rect6.setFill("orange")
                                                        rect6.draw(win12)
                                                        text13=Text(Point(140,150),"   18 march 2023-25 march 2023")
                                                        text13.setSize(16)
                                                        text13.draw(win12)
                                                        text14=Text(Point(98,200),"  classes             timing")
                                                        text14.setSize(16)
                                                        text14.draw(win12)
                                                        text15=Text(Point(98,230),"                  18 march 2023           5:45pm-7:15pm")
                                                        text15.draw(win12)
                                                        text16=Text(Point(98,255),"                  20 march 2023           5:30pm-7:00pm")
                                                        text16.draw(win12)
                                                        text17=Text(Point(98,280),"                  22 march 2023           5:00pm-6:30pm")
                                                        text18=Text(Point(98,305),"                  24 march 2023           6:00pm-7:30pm")
                                                        text19=Text(Point(98,330),"                  25 march 2023           6:00pm-7:30pm")
                                                        text17.draw(win12)
                                                        text18.draw(win12)
                                                        text19.draw(win12)
                                                        rect=Rectangle(Point(295,130),Point(395,150))
                                                        rect.setFill("green")
                                                        rect.draw(win12)
                                                        text20=Text(Point(335,140),"upcoming")
                                                        text20.setFill("white")
                                                        text20.setSize(10)
                                                        text20.draw(win12)
                                                        text21=Text(Point(150,500),"""tutor:
                        ashok yadav""")
                                                        text21.setSize(15)
                                                        text21.draw(win12)
                                                        def buttons():
                                                            but = Rectangle(Point(150, 640), Point(550, 670))  # points are ordered ll, ur
                                                            but1= Rectangle(Point(700, 700), Point(740, 720))
                                 
                                                            but.setFill("orange")
                                                            but1.setFill("orange")
                                                            but.draw(win12)
                                                            but1.draw(win12)
                                                            text22 = Text(Point(340, 655), "enrol")
                                                            text22.draw(win12)
                                                            text23 = Text(Point(720, 710), "back")
                                                            text23.draw(win12)
                                                            return but1,but
                                                        def inside(point, rectangle):
                                                            """ Is point inside rectangle? """
                                                        
                                                            ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                            ur = rectangle.getP2()

                                                            return ll.getX() < point.getX() <ur.getX() and ll.getY() < point.getY()<ur.getY()

                               
                            
                           
                                                        but1,but = buttons()
                                                        text23=Text(Point(275,700),"")
                                                    
                                                        text23.draw(win12)
                                                        while True:
                                                            clickPoint4 = win12.getMouse()

                                                            if clickPoint4 is None:
                                                                pass
                                                            elif inside(clickPoint4,but1):
                                                                win12.close()
                                                                func8()
                                                            elif inside(clickPoint4,but):
                                                                text23.setText("successfully enrolled!")
                                                            
                                                            else:
                                                                pass
                                            func8()
                                                
                                               
                                                
                                        elif inside(clickPoint1,button2):
                                            win2.close()
                                            win5=GraphWin("book a councelling session",900,750)
                                            win5.setBackground("yellow")
                                            text=Text(Point(280,30),"book a free councelling session")
                                            text.setSize(25)
                                            text.draw(win5)
                                            text2=Text(Point(50,200),"class")
                                            text2.draw(win5)
                                        
                                            text1=Text(Point(50,150),"name")
                                            text1.draw(win5)
                                            text6=Text(Point(60,250),"phone no")
                                            text6.draw(win5)
                                            text3=Text(Point(55,300),"email id")
                                            text3.draw(win5)
                                            text4=Text(Point(70,350),"suitable date")
                                            text4.draw(win5)
                                            text5=Text(Point(70,400),"suitable time")
                                            text5.draw(win5)
                                            t1_entry=Entry(Point(300,150),width="25")
                                            t2_entry=Entry(Point(300,200),width="25")
                                            t3_entry=Entry(Point(300,250),width="25")
                                            t4_entry=Entry(Point(300,300),width="25")
                                            t5_entry=Entry(Point(300,350),width="25")
                                            t6_entry=Entry(Point(300,400),width="25")
                                            t1_entry.setFill("white")
                                            t2_entry.setFill("white")
                                            t3_entry.setFill("white")
                                            t4_entry.setFill("white")
                                            t5_entry.setFill("white")
                                            t6_entry.setFill("white")
                                            t1_entry.draw(win5)
                                            t2_entry.draw(win5)
                                            t3_entry.draw(win5)
                                            t4_entry.draw(win5)
                                            t5_entry.draw(win5)
                                            t6_entry.draw(win5)
                                            def buttons():
                                                left1 = Rectangle(Point(200, 540), Point(500, 590))  # points are ordered ll, ur

                                                button=Rectangle(Point(850,720), Point(890, 740))
                                                left1.setFill("orange")
                                                button.setFill("orange")
                                                left1.draw(win5)
                                                button.draw(win5)
                                                text = Text(Point(340, 565), "book")
                                                text.draw(win5)
                                                text = Text(Point(870, 730), "back")
                                                text.draw(win5)

                                                return left1,button
              
                                            def inside(point, rectangle):
                                                """ Is point inside rectangle? """

                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                ur = rectangle.getP2()

                                                return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                           
                        
                        
                                            left1,button = buttons()

                                            text2=Text(Point(300,630),"")
                                            text2.setFill("red")
                                            text2.draw(win5)
                                            while True:
                                                clickPoint1 = win5.getMouse()

                                                if clickPoint1 is None:  # so we can substitute checkMouse() for getMouse()
                                                    pass
                                                elif inside(clickPoint1, left1):
                                                    text2.setText("successfully booked!")
                                                elif inside(clickPoint1, button):
                                                    win5.close()
                                                    func7()
                                                    

                                                else:
                                                    pass
                                        elif inside(clickPoint1,button3):
                                            win2.close()
                                            win3=GraphWin("long term batches",900,750)
                                            text=Text(Point(300,150),"1 month course-      5000")
                                            text.setSize(15)
                                            text.draw(win3)
                                            text1=Text(Point(300,250),"6 months course-    25000")
                                            text1.setSize(15)
                                            text1.draw(win3)
                                            text2=Text(Point(300,350),"1 year course-    50000")
                                            text2.setSize(15)
                                            text2.draw(win3)                 
                                            
                                                      
                                            rect6=Rectangle(Point(0,0),Point(900,100))
                                            rect6.setFill("orange")
                                            rect6.draw(win3)
                                            def buttons():
                                                

                                                button= Rectangle(Point(860, 670), Point(890, 690))
                                                
                                                button.setFill("orange")
                                                
                                                button.draw(win3)
                                                
                                                text1 = Text(Point(875, 680), "back")
                                                text1.draw(win3)
                                                return button
                                            def inside(point, rectangle):
                                                """ Is point inside rectangle? """

                                                ll = rectangle.getP1()  # assume p1 is ll (lower left)
                                                ur = rectangle.getP2()

                                                return ll.getX() < point.getX()<ur.getX()  and ll.getY() < point.getY()<ur.getY()

                                               
                                            
                                           
                                            button = buttons()

                                            
                                            while True:
                                                
                                                clickPoint = win3.getMouse()
                                                
                                                if clickPoint is None:  # so we can substitute checkMouse() for getMouse()
                                                    pass
                                                elif inside(clickPoint, button):
                                                    win3.close()
                                                    func7()
                                            
                                            
                                        else:
                                            pass
                                func7()                                        
                            
                            
                        else:
                            pass

                func6()               
               
                  
               
                
                
            else:
                pass

    func5()            
            
main()
   


     
        

                    
