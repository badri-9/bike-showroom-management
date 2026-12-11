class  Showroom:
    location="Ameerpet, Hyderabad"
    def display_showroom(self):
        print("We have GT650,KTM,Ninja,RX100")
class GT650(Showroom):
    cc1=650
    rpm1=220
    mileage1=21
    def __init__(self):
        self.price1=input("Enter GT650 Amount :")
    def display_GT650(self):
        print('CC:',self.cc1,'RPM:',self.rpm1,'Mileage:',self.mileage1,'Price:', self.price1)
        print('Location:',self.location)
class KTM(Showroom):
    cc2=350
    rpm2=200
    mileage2=24
    def __init__(self):
        self.price2=input("Enter KTM Amount:")

    def display_KTM(self):
        print('CC:',self.cc2,'RPM:',self.rpm2,'Mileage:',self.mileage2,'Price:',self.price2)
        print('Location:',self.location)
class Ninja(Showroom):
    cc3=1200
    rpm3=350
    mileage3=6
    def __init__(self):
        self.price3=input("Enter Ninja Amount:")
    def display_Ninja(self):
        print('CC:',self.cc3,'RPM:',self.rpm3,'Mileage:',self.mileage3,'Price:',self.price3)
        print('Location:',self.location)
class RX100(Showroom):
    cc4=110
    rpm4=40
    mileage4=32
    def __init__(self):
        self.price4=input("Enter RX100 Amount:")
    def display_Rx100(self):
        print('CC:',self.cc4,'RPM:',self.rpm4,'Mileage:',self.mileage4,'Price:',self.price4)
        print('Location:',self.location)
class customer(GT650,KTM,Ninja,RX100):
    def __init__(self):
        GT650.__init__(self)
        KTM.__init__(self)
        Ninja.__init__(self)
        RX100.__init__(self)
        
    def display_customer(self):
        self.display_showroom()

        a=input('enter which vehicle you want to ride:').strip().lower()
        
        if a == "gt650":
            print("......WOaHHHHHHHHHHHHH......")
            print(".....Superrrruuuuuu.....")
            self.display_GT650()
            
        elif a == "ktm":
            print("......WOaHHHHHHHHHHHHH......")
            print(".....Superrrruuuuuu.....")
            self.display_KTM()
        elif a == "ninja":
            print("......WOaHHHHHHHHHHHHH......")
            print(".....Superrrruuuuuu.....")
            self.display_Ninja()
        
        elif a ==  "rx100":
            print("......WOaHHHHHHHHHHHHH......")
            print(".....Superrrruuuuuu.....")
            self.display_Rx100()
        else:
            print('Sorry! This is not Available......')
    
ob=customer()
ob.display_customer()


