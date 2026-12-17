def isIsomorphic(s: str, t: str) -> bool:
    
    def Validator(Word):
        Temp_Word = {}
        Sum_Word = 0

        for Index in range(len(Word)):
            
            Temp_Word[Word[Index]] = Index

            if Word[Index] not in Temp_Word:
                Sum_Word += Index
            else:
                Sum_Word += Temp_Word[Word[Index]]
                
        return Sum_Word
    
    print(Validator(s))
    print(Validator(t))
        
    return Validator(s) == Validator(t)    

isIsomorphic("t12","p23")
        