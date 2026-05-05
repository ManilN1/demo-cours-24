import unittest
import sys
from demo4_AdresseIP import Adresse_Format_ip, Adresse_ip, Masque_ip 

class Tests_Adresse_Format_ip(unittest.TestCase):
    def test_instanciation_classe_abstraite(self) :
        # Arrange / Act / Assert
        with self.assertRaises(TypeError) as e :
            ip_format = Adresse_Format_ip("1.1.1.1")


class Tests_Adresse_IP(unittest.TestCase):
    def test_ip_valide(self):
        pass

    def test_ips_invalide(self) :
        pass

    def test_verifier_format_attendu(self) :
        pass

    def test_verifier_format_ip_mauvaise_longueur(self):
        pass


class Tests_Masque_IP(unittest.TestCase):
    pass


    
if __name__ == '__main__':
    unittest.main(verbosity=2)

