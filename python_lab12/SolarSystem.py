import math
import turtle
import UniversalGravity
import Sun
import Planet

class solarSystem:
    def __init__(self):
        self.Sun: Sun.Sun=None
        self.Planets: list[Planet.Planet] = []

    def __str__(self):
        print("Name:", self.Sun.name)
        for planet in self.Planets:
            print(planet)

    def addPlanet(self, newPlanet: Planet.Planet):
        if newPlanet not in self.Planets:
            self.Planets.append(newPlanet)

    def addSun(self, newSun: Sun.Sun):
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


            acc_x = UniversalGravity.UniversalGravity.g * self.Sun.getMass() * dist_x / new_distance ** 3
            acc_y = UniversalGravity.UniversalGravity.g * self.Sun.getMass() * dist_y / new_distance ** 3


            Planet.setVelocityX(Planet.getVelocityX() + dt * acc_x)
            Planet.setVelocityY(Planet.getVelocityY() + dt * acc_y)