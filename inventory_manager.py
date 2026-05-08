# my inventory
#replace global vars
#img
#from main import getPlayerName


class InventoryManager:
    def __init__(self):
        self.trust = 0
        self.strength = 0 # mayb
        self.has_knife = False

    def add_trust(self, amount=1):
        self.trust += amount
    # getter ascessor
    def get_trust(self):
        return self.trust
#maybe add strenght
    def increase_strength(self):
        self.strength += 1

    # getter ascessor
    def get_strength(self):
        return self.strength

    def give_knife(self):
        self.has_knife = True

    # getter ascessor
    def has_the_knife(self):
        return self.has_knife


    def reset(self):
        self.trust = 0
        self.strength = 0
        self.has_knife = False
