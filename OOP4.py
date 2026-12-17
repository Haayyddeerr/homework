class Pet:
    def __init__(self,name,energy=50):
        self.name=name
        self._energy=energy

    @property
    def energy(self):
        return self._energy

    def set_energy(self,x):
        self._energy=max(0,min(100,x))
    
    def rest(self):
        self.set_energy(self._energy+20)
        return self._energy
    
    def play(self):
        self.set_energy(self._energy-15)
        return self._energy

pet1=Pet("Milo",95)
print(pet1.rest())
pet1=Pet("Milo",5)
print(pet1.play())