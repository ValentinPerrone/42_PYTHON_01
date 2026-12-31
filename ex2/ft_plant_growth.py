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
        self.height = self.height + self.growth

    def age(self):
        self.days += 1
        self.grow()

def main():
    rose = Plant("Rose", 25, 30, 0.8)
    rose_siz = rose.height
    print("===  Garden Plant Growth  ===")
    rose.show()
    for i in range(0, 7):
        print(f"===  Day", i, "===")
        rose.age()
        rose.show()
    rose_growth = rose.height - rose_siz
    print(f"Growth this week: {rose_growth:.1f}cm")

if __name__ == "__main__":
    main()