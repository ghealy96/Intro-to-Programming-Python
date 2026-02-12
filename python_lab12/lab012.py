import math
import turtle


class UniversalGravity:
    g: float=  .00005


class Planet:
    def __init__(self, name:str,radius : float, mass: float, distance: float, positionX: float, positionY: float, velocityX: float, velocityY: float,color:str):
        self.name = name
        self.mass = mass
        self.radius = radius
        self.distance = distance
        self.positionX = positionX
        self.positionY = positionY
        self.velocityX = velocityX
        self.velocityY = velocityY
        self.turt=turtle.Turtle()
        self.turt.color(color)
        self.turt.shape('circle')
        self.turt.penup()
        self.turt.goto(self.positionX,self.positionY)
        self.turt.pendown()

    def setColor(self,color:str):
        self.turt.color(color)

    def __str__(self):
        return f"Planet ({self.name}, Mass={self.mass},X={self.positionX} , Y={self.positionY}) "

    def getMass(self):
        return self.mass
    def getRadius(self):
        return self.radius
    def getDistance(self):
        return self.distance

    def getPositionX(self):
        return self.positionX
    def getPositionY(self):
        return self.positionY
    def getVelocityX(self):
        return self.velocityX
    def getVelocityY(self):
        return self.velocityY
    def setVelocityX(self, newVelocity):
        self.velocityX = newVelocity
    def setVelocityY(self, newVelocity):
        self.velocityY = newVelocity
    def setPositionX(self, newPosition):
        self.positionX = newPosition
    def setPositionY(self, newPosition):
        self.positionY = newPosition
    def moveTo(self,newX,newY):
        self.positionX=newX
        self.positionY=newY
        self.turt.goto(self.positionX,self.positionY)
class Sun:

    def __init__(self, name:str , mass:float,Radius:float,temp:float, positionX:float, positionY:float):
        self.name = name
        self.Radius = Radius
        self.mass = mass
        self.temp = temp
        self.positionX = positionX
        self.positionY = positionY

        self.turt=turtle.Turtle()
        self.turt.color('yellow')
        self.turt.shape('circle')
        self.turt.penup()
        self.turt.goto(self.positionX,self.positionY)
        self.turt.pendown()

    def __str__(self):
        print("Name:", self.name)
        print("Mass:", self.mass)
        print("Position:", self.positionX)
        print("Position:", self.positionY)

    def getPositionX(self):
        return self.positionX

    def getPositionY(self):
        return self.positionY

    def setPosition(self, newPositionX, newPositionY):
        self.positionX = newPositionX
        self.positionY = newPositionY

    def getMass(self):
        return self.mass

class solarSystem:
    def __init__(self):
        self.Sun: Sun=None
        self.Planets: list[Planet] = []

    def __str__(self):
        print("Name:", self.Sun.name)
        for planet in self.Planets:
            print(planet)

    def addPlanet(self, newPlanet: Planet):
        if newPlanet not in self.Planets:
            self.Planets.append(newPlanet)

    def addSun(self, newSun: Sun):
        self.Sun = newSun

    def showPlanets(self):
        for planet in self.Planets:
            print(planet)

    def movePlanets(self):
        dt = .1  # Constant time interval for each solar system iteration.

        for Planet in self.Planets:

            Planet.moveTo(
                Planet.getPositionX() + dt * Planet.getVelocityX(),
                Planet.getPositionY() + dt * Planet.getVelocityY())


            dist_x = self.Sun.getPositionX() - Planet.getPositionX()
            dist_y = self.Sun.getPositionY() - Planet.getPositionY()
            new_distance = math.sqrt(dist_x ** 2 + dist_y ** 2)


            acc_x = UniversalGravity.g * self.Sun.getMass() * dist_x / new_distance ** 3
            acc_y = UniversalGravity.g * self.Sun.getMass() * dist_y / new_distance ** 3


            Planet.setVelocityX(Planet.getVelocityX() + dt * acc_x)
            Planet.setVelocityY(Planet.getVelocityY() + dt * acc_y)


class Simulation:
    def __init__(self, solarSystem: solarSystem,width:int, height:int, numPeriods:int):
        self.solarSystem=solarSystem
        self.width=width
        self.height=height
        self.numPeriods=numPeriods
        self.turt=turtle.Turtle()
        self.turt.hideturtle()
        self.screen=turtle.Screen()
        self.screen.setup(width=self.width,height=self.height)
        self.screen.bgcolor('black')
        self.turt.clear()
        #self.screen.tracer(0)

    def runD(self):
        self.solarSystem.showPlanets()
        for a_move in range(self.numPeriods):
            self.solarSystem.movePlanets()
            self.solarSystem.showPlanets()
        self.freeze()

    def run(self):
        print(f"Starting simulation for {self.numPeriods} steps...")

        # We perform the loop, but we DO NOT print inside it.
        for a_move in range(self.numPeriods):
            self.solarSystem.movePlanets()

            # Only update the graphics every 1000 steps to make it fast
            if a_move % 10 == 0:
                self.solarSystem.showPlanets()
                self.screen.update()

        print("Simulation finished.")
        self.freeze()

    def freeze(self):
        self.screen.exitonclick()



if __name__ == '__main__':
    solar_system = solarSystem()
    simulation = Simulation(solar_system, 500, 500, 200000)

    the_sun = Sun("SOL", 100000000, 15,5800,0,0)
    solar_system.addSun(the_sun)

    earth = Planet("EARTH", 47.5, 100, 75, 75.0, 0.0, 0.0, 10.0, "blue")
    solar_system.addPlanet(earth)

    v_earth_orbit = math.sqrt(UniversalGravity.g * 100000000 / 150)

    Dearth = Planet("DEARTH", 4.0, 1000.0, 150,
                   150, 0.0,
                   0.0, v_earth_orbit * .995, "green")
    solar_system.addPlanet(Dearth)

    mars = Planet("MARS", 40.5, 10, 62, 10.0, 125.0, -8,0, "red")
    solar_system.addPlanet(mars)


    simulation.run()