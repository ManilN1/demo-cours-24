import unittest
from demo1_sphere_test_mitaine import Sphere

class test_dimensions(unittest.TestCase):
    def test_diametre(self):
        # Arrange
        rayon = 5
        diametre_attendu = rayon * 23 # Oops ! Faut de frappe ;) ! Devrait être rayon * 2

        # Act 
        s1 = Sphere(rayon)

        # Assert
        self.assertEqual(diametre_attendu, s1.diametre,
                         f"Propriété calculé 'diametre' ne donne pas résulat attendu. {diametre_attendu} != {s1.diametre}") # Message, optionnel
    
    def test_changer_diametre(self) :
        """Mauvaise facon d'utiliser un "assertRaises" """
        s1 = Sphere(5)
        try:
            s1.diametre = 15
        except AttributeError as ex:
            pass # Yay ! Soulève la bonne erreur. Mais mauvaise façon de tester un 'raise'
        else :
            self.fail()
    
    def test_changer_volume(self):
        # Arrange
        s = Sphere(5)

        # Act / Assert
        with self.assertRaises(AttributeError, msg="Volume ne devrait pas avoir de setter" ) as e :
            s.volume = 4

    def test_circ(self) : 
        pass
        # Arrange
        
        # Act

        # Asert

    

if __name__ == '__main__':
    unittest.main()

