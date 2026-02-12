import math
import turtle
import UniversalGravity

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