from graphics import*
d2={}

    
def text(p1,p2,st,win,col2="black",face="courier",size=11):
    t=Text(Point(p1,p2),st)
    t.setFill(col2)
    t.setSize(size)
    t.setFace(face)
    t.draw(win)
    
def circle(a,b,c,win,colour="white"):
    cir=Circle(Point(a,b),c)
    cir.setFill(colour)
    cir.draw(win)
    
def poly(win):
    poly=Polygon(Point(371,271),
                Point(380,271),
                 Point(300,200),
                 Point(350,254),
                 Point(460,448))
    poly.setFill(color_rgb(255,0,255))
    poly.draw(win)
    time.sleep(1.5)
    pol=Polygon(Point(460,448),
                Point(500,300),
                Point(515,350))
        
    pol.setFill(color_rgb(255,0,255))
    pol.draw(win)    


def entry(p1,p2,w,win,col="white"):
    a=Entry(Point(p1,p2),width=w)
    a.setFill(col)
    a.draw(win)
    b=a.getText()
    return b

def rectangle(a,b,c,d,col,win):
    rec=Rectangle(Point(a,b),Point(c,d))
    rec.setFill(col)
    rec.draw(win)
    return rec
    
    
def inside(point,rect):
    ll=rect.getP1()
    ur=rect.getP2()

    return ll.getX()<point.getX()<ur.getX() and ll.getY() < point.getY()<ur.getY()
        
def image(a,b,nm,win):
    img=Image(Point(a,b),nm)
    img.draw(win)
