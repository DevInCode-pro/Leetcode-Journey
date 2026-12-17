class Solution:
    def romanToInt(self, s: str) -> int:
        tot=0
        roman={"I":1,
           "V":5,
           "X":10,
           "L":50,
           "C":100,
           "D":500,
           "M":1000,
        }
        for A,B in zip(s,s[1:]):
            if roman[A]<roman[B]:
                tot=tot-(roman[A])
            elif roman[A]==roman[B]:
                tot=tot+(roman[A])
            else:
                tot=tot+(roman[A])
        return tot + (roman[s[-1]])




        
        

        