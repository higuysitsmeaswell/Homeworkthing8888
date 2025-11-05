import pygame

class Cars():
    def __init__(self):
    
            self.speed = 200
            self.engine =  False
            self.battery = True
            self.seats = 5
    def mercedes(self):
            self.speed = 150
            self.engine =  True
            self.battery = False
            self.seats = 5
    def toyota(self):
            self.speed = 112
            self.engine =  True
            self.battery = True
            self.seats = 5
    def BMW(self):
            self.speed = 175
            self.engine =  True
            self.battery = False
            self.seats = 4
            print("BMW gives {} speed and have {} seats".format(self.speed,self.seats))

car1 = Cars()

car1.BMW()