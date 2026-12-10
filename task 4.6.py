km = float(input("Enter distance in km: "))
c = 299_792.458
au = 149_597_870.7
ly = 9.461e12
lights = km / c
astrou = km / au
lighty = km / ly
print(f"Light-seconds: {lights:.3e}")
print(f"AU:           {astrou:.3e}")
print(f"Light-years:  {lighty:.3e}")
