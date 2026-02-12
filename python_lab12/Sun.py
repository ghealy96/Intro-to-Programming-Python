import math
import turtle
import UniversalGravity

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