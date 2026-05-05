from math import pi

class Sphere:
    def __init__(self, pRayon) -> None:
        self.rayon = pRayon 

    
    @property
    def rayon(self) : return self._rayon
    @property
    def circonference(self): return 2 * pi * self._rayon 
    @property
    def volume(self): return 4 / 3 * pi * (self._rayon ** 3) 
    @property
    def diametre(self) : return self._rayon*2

    @rayon.setter
    def rayon(self, pRayon):
        if type(pRayon) != int and type(pRayon) != float: 
            raise TypeError("Le rayon doit être de type <int>. type fourni :",type(pRayon)) 
        if pRayon <= 0 : 
            raise ValueError("Le rayon doit avoir une valeur positive. Valeur fourni:",pRayon)
        self._rayon = pRayon



# Série de tests faits à la main.
if __name__ == "__main__" :
    #################################
    #       Tests positifs :        #
    #################################
    s1 = Sphere(10)
    c_attendu = 2 * pi * 10
    v_attendu = 4/3 * pi * (10 * 10 * 10)
    diametre_attendu = 10 *2

    if (s1.rayon == 10 and 
        s1.circonference == c_attendu and
        s1.volume == v_attendu and 
        s1.diametre == diametre_attendu):
        print("Tests positif résussie !")
    else :
        print("!!! Test 1 échoué.")
    s1.rayon = 20

    if s1.rayon == 20 :
        print("Tests positif résussie !")
    else :
        print("!!! Test 2 échoué.")



    #################################
    #       Tests négatifs :        #
    #################################

    try : 
        s1 = Sphere(-10)
    except ValueError as e : 
        print(f"Tests réussie :{e}")
    else:
        print("!!! Test 1 échoué.")

    try : 
        s2 = Sphere("cinq")
    except TypeError as e : 
        print(f"Tests réussie :{e}")
    else:
        print("!!! Test 2 échoué.")

    try : 
        s3 = Sphere(20)
        s3.rayon = -10
    except ValueError as e: 
        print(f"Tests réussie :{e}")
    else:
        print("!!! Test 3 échoué.")

    try :
        s4 = Sphere(20)
        s4.rayon = "cinq"
    except TypeError as e: 
        print(f"Tests réussie :{e}")
    else:
        print("!!! Test 4 échoué.")
    

    print("\nValeurs de s3 : ")
    print("rayon:",s3.rayon," circ:",s3.circonference," vol:",s3.volume)



