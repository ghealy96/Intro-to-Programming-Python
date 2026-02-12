import math
import turtle
import UniversalGravity
import SolarSystem

class Simulation:
    def __init__(self, SolarSystem: SolarSystem,width:int, height:int, numPeriods:int):
        self.solarSystem=SolarSystem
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
