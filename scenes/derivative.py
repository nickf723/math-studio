from manimlib import *

class SecantToTangent(Scene):
    def construct(self):
        axes = Axes(x_range=(-2,3,1), y_range=(-1,8,1), width=10,height=5)
        graph = axes.get_graph(lambda x:x*x,x_range=(-2,2.7),color=BLUE)
        title = Text("From secant to tangent").scale(.7).to_edge(UP)
        h = ValueTracker(1.5)
        p = Dot(axes.c2p(1,1),color=GREEN)
        q = always_redraw(lambda: Dot(axes.c2p(1+h.get_value(),(1+h.get_value())**2),color=PINK))
        sec = always_redraw(lambda: Line(axes.c2p(-.5,1-1.5*(2+h.get_value())),axes.c2p(2.5,1+1.5*(2+h.get_value())),color=YELLOW))
        self.play(Write(title),ShowCreation(axes),ShowCreation(graph))
        self.play(FadeIn(p),FadeIn(q),ShowCreation(sec))
        self.play(h.animate.set_value(.01),run_time=5)
        self.wait(2)
