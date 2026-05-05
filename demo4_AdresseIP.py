from abc import ABC, abstractmethod

class ErreurFormatIP(ValueError) : pass


class Adresse_Format_ip (ABC) :
    def __init__(self, p_new_IP:str):
        self._adresse:str
        self.adresse = p_new_IP
    
    @property
    def adresse(self) : return self._adresse

    @adresse.setter
    def adresse(self, p_new_IP:str) :
        self._verifier_format(p_new_IP)
        self._adresse = p_new_IP
    
    @property
    def bits(self) :
        """Retourne une liste de int correspondant aux bits de l'adresse"""
        bits_s:list[str] = self._adresse.split(".") 
        return [int(bits_s[0]), int(bits_s[1]), int(bits_s[2]), int(bits_s[3])]

    @abstractmethod
    def _verifier_format(self, p_adresse:str) :
        """Valide le format de l'adresse."""
        pass # Ne devrait pas contenir de code. Définit dans les classes filles


class Adresse_ip (Adresse_Format_ip):
    def __init__(self, p_adresse_IP:str):
        super().__init__(p_adresse_IP)

    def _verifier_format(self, p_adresse:str):
        ip_split:list[str] = p_adresse.split('.')
        if (len(p_adresse.split('.')) != 4 ) :
            raise ErreurFormatIP("Une adresse IP est de 4 bit.")
        for bit in ip_split :
            if int(bit) < 0 or int(bit) > 255 :
                raise ErreurFormatIP("Chaque bit doit être entre 0 et 255 inclusivement.")

    def __eq__(self, autre_ip:'Adresse_ip') -> bool :
        return self.adresse == autre_ip.adresse

    def __str__(self):
        return self.adresse

class Masque_ip (Adresse_Format_ip) :
    def __init__(self, p_adresse_IP:str):
        super().__init__(p_adresse_IP)

    def _verifier_format(self, p_adresse:str):
        bits_valides:tuple[int] = (0, 255)
        ip_split:list[str] = p_adresse.split('.')
        if (len(p_adresse.split('.')) != 4 ) :
            raise ErreurFormatIP("Une adresse IP est de 4 bit.")
        for bit in ip_split :
            if int(bit) not in bits_valides :
                raise ErreurFormatIP("Adresse masque non-valide.")
        if not (ip_split[0] >= ip_split[1] >= ip_split[2] >= ip_split[3]) : 
            raise ErreurFormatIP("Adresse IP non valide. Chaque bit doit être plus petit (ou égal) que le précédant.")

