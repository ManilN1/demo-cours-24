import unittest
import sys



class MyTestCase(unittest.TestCase):
    @unittest.skip("Test incomplet")
    def test_nothing(self):
        pass
        self.fail("Cette instruction ne devrait pas avoir lieu")

    @unittest.skipIf(sys.version < "3.2","version python")
    def test_format(self):
        # Tests that work for only a certain version of the lib
        pass

    @unittest.skipUnless(sys.platform.startswith("win"), "Test sur machines Windows")
    def test_windows_support(self):
        # tests qui nécessite Windows
        self.assertEqual(sys.platform, "win32")


    @unittest.skipUnless(sys.platform.startswith("lin"), "Test sur machine Linux Windows")
    def test_linux_support(self):
        # tests qui nécessite Linux
        pass
    
    
if __name__ == '__main__':
    unittest.main(verbosity=2)

