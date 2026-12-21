import unittest
from calculations import flux,rejection,mass
class Tests(unittest.TestCase):
    def test_flux(self): self.assertAlmostEqual(flux(10,10,15),40)
    def test_rejection(self): self.assertAlmostEqual(rejection(100,1),99)
    def test_mass(self): self.assertAlmostEqual(mass(.01,5,351.45),.0175725)
    def test_invalid(self):
        with self.assertRaises(ValueError): flux(1,0,1)
if __name__=='__main__': unittest.main()
