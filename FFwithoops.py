#predicting player's performance using some game factors
class Player:
    def __init__(self,name,uid,Level,bType,kdr):
        self.name = name
        self.uid = uid
        self.Level = Level
        self.bType = bType
        self.kdr = kdr
    def Performance(self):
        if self.Level >=30 and self.bType == "Legendary" and self.kdr >= 4.00:
            return f"THE PLAYER WITH UID {self.uid} and with IGN {self.name} is a PRO player"
        elif self.Level>=30 and self.kdr>=4.00:
            return f"THE PLAYER WITH UID {self.uid} and with IGN {self.name} is a PRO player"
        elif self.kdr>=4.00:
             return f"THE PLAYER WITH UID {self.uid} and with IGN {self.name} is a PRO player"
        else:
             return f"THE PLAYER WITH UID {self.uid} and with IGN {self.name} is a NOOB player"
raj_plays = Player("RAJ_PLAYS",16630,62,"average",4.45)
reble_faaz = Player("REBLE_FAAZ",16640,75,"Legendary",7.39)
siva_reddy = Player("SIVA_REDDY",16650,55,"average",2.23)
print(raj_plays.Performance())
print(reble_faaz.Performance())
print(siva_reddy.Performance())








