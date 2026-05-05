import unittest

class test_methodes_string(unittest.TestCase):
    def test_upper(self):
        # Arrange
        var1 = 'foo'
        # Act
        var2 = var1.upper()
        # Assert
        self.assertEqual('FOO',var2)

    def test_isupper(self):
        # Arrange
        s = "foo"
        # Act
        s_u = s.upper()
        # Assert
        # plusieurs options :
        self.assertEqual("FOO", s_u,
                         f".upper ne capitalize pas bien toutes les lettres {s_u} != 'FOO'")
        
        self.assertEqual( "FOO", s.upper() )

        # l'instruction "assert" fait partie de la librairie standard mais ne permet pas les messages personnalisé.
        # Standard dans le framework 'pytest' mais pas avec 'unittest'
        assert "FOO" == s_u
        # C'est la même chose que self.assertTrue mais sans le message personnalisé.
        self.assertTrue('FOO' == s_u ,
                        "Mauvaise utilisation de 'assertTrue', devrait utiliser 'assertEqual'")

        self.assertFalse('Foo'.isupper())

    def test_split(self):
        # Arrange
        s = 'hello world'
        # Act
        s_split = s.split()
        # Assert
        self.assertEqual( ['hello', 'world'], s_split)

        with self.assertRaises(TypeError):  # Vérifie que le split échoue lorsqu'on ne sépare pas avec un charactère
            s.split(2)

if __name__ == '__main__':
    unittest.main(verbosity=2)



