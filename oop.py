class Araba:
    def __init__(self,marka,model,renk):
        self.marka=marka
        self.model=model
        self.__renk=renk#kapsül
        self.calisiyormu=True

    def hareket(self):
        if not self.calisiyormu:
            print(f"{self.marka} {self.model} {self.renk}  araç çalıştırıldı")
        else:
            print(f"{self.marka} zaten çalışıyor")
    def bilgiver(self):
        durum="çalışıyor" if self.calisiyormu else "duruyor"
        print(f"{self.marka} durum: {durum}")
    def getrenk(self):
        return self.__renk#kapsül
    def setrenk(self,yenirenk):
        self.__renk=yenirenk
        return self.__renk