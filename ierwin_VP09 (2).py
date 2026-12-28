from vpython import *
#Web VPython 3.2

scene.width = 700
scene.height = 400

## constants and data
g = 9.8
mball = 0.25
L0 = 0.5
ks = 10
deltat = 0.001
mu = 0.05
eta = 0.2


wall = box(pos=vector(0,0,0), size=vector(0.05,0.2,0.05))

ball = sphere(pos=vector(0.6*L0,0,0),
              radius=0.025, color=color.green)

ground = box(pos=vector(L0,-0.025,0),
             size=vector(2*L0,0.01,0.1))

spring = helix(pos=wall.pos, axis=ball.pos-wall.pos,
               color=color.orange, thickness=.003,
               coils=40, radius=0.015)

## initial values
t = 0
pball = mball*vector(-0.4,0,0)

## improve the display
scene.range = 0.4
scene.center = ground.pos

## energy graph
energy_graph = graph(title="Energy vs. Time",
                     xtitle="Time (s)",
                     ytitle="Energy (J)",
                     width=700,
                     height=300)

K_curve = gcurve(graph=energy_graph,
                 color=color.blue, label="Kinetic Energy")

U_curve = gcurve(graph=energy_graph,
                 color=color.red, label="Spring Potential Energy")

total_curve = gcurve(graph=energy_graph,
                     color=color.green, label="K + U")

## plot initial energies
s = mag(ball.pos-wall.pos) - L0
K = mag(pball)**2/(2*mball)
U = 0.5*ks*s**2

K_curve.plot(t, K)
U_curve.plot(t, U)
total_curve.plot(t, K+U)


scene.waitfor('click')


while t < 20:
    rate(1000)

    ## spring force
    L = ball.pos-wall.pos
    Lmag = mag(L)
    Lhat = L/Lmag
    s = Lmag-L0

    Fspring = -ks*s*Lhat

    ## kinetic friction
    Ffriction = vector(0,0,0)

    if mag(pball) > 0:
        Ffriction = -mu*mball*g*hat(pball)

    ## viscous force 
    F_v = -eta*pball

    ## gravity and the normal force cancel vertically
    Fnet = Fspring + Ffriction + F_v

    ## update momentum and position
    pball = pball + Fnet*deltat
    ball.pos = ball.pos + (pball/mball)*deltat

    ## update spring and time
    spring.axis = ball.pos-wall.pos
    t = t+deltat

    ## updated energies
    s = mag(ball.pos-wall.pos)-L0

    K = mag(pball)**2/(2*mball)
    U = 0.5*ks*s**2

    K_curve.plot(t, K)
    U_curve.plot(t, U)
    total_curve.plot(t, K+U)