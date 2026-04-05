"""
File: icecream.py
Author: Spencer Woodbury
Date: 2/29/2024
Section: 40
E-mail: spencew2@umbc.edu
Description: lab 4?.
"""

if __name__ == "__main__":
    ice_cream_flavors = ["vanilla", "strawberry", "chocolate"]
    toppings = ["caramel", "marshmallow", "gummi bears"]
    for i in range(len(ice_cream_flavors)):
        if i == 1:
            print(ice_cream_flavors[i], "is fine on its own!")
        else:
            for n in range(len(ice_cream_flavors)):
                print(ice_cream_flavors[i], "is tasty with", toppings[n])
