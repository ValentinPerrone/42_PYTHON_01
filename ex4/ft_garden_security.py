#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, days: int, growth: int):
        self.name = name
        self.height = height
        self.days = days
        self.growth = growth

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")

    def grow(self):
        self.height += self.growth

    def age(self):
        self.days += 1
        self.grow()