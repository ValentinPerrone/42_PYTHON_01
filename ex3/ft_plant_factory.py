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

def main():
    list = [
        Plant("Rose", 25, 30, 0.8),
        Plant("Oak", 200, 365, 0.8),
        Plant("Cactus", 5, 90, 0.8),
        Plant("Sunflolwer", 80, 45, 0.8),
        Plant("Fern", 15, 120, 0.8),
    ]
    print("=== Plant Factory Output ===")
    for i in list:
        print(f"Created:", end = " ")
        i.show()

if __name__ == "__main__":
    main()