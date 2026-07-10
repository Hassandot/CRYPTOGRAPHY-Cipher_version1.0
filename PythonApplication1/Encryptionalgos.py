import copy
import enum
import random
from threading import currentThread
from typing import Dict,List,Tuple
class caesarcipher:
    def Encrypt(plainText:str,shiftKey:int)->str:
        alphabets: Dict[str, int] = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6,
                                    'H': 7, 'I': 8, 'J': 9, 'K': 10, 'L': 11, 'M': 12, 'N': 13,
                                    'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20,
                                    'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25}
        indexBasedAlphabets: Dict[int, str] = { 0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F',
                                                6: 'G', 7: 'H', 8: 'I', 9: 'J', 10: 'K', 11: 'L',
                                                12: 'M', 13: 'N', 14: 'O', 15: 'P', 16: 'Q', 17: 'R',
                                                18: 'S', 19: 'T', 20: 'U', 21: 'V', 22: 'W', 23: 'X',
                                                24: 'Y', 25: 'Z'}
        cipherText:str=''
        for character in plainText:
            if character.islower():
                cipherText+=indexBasedAlphabets[(alphabets[character.upper()]+shiftKey)%26].lower()
            else:
                cipherText+=indexBasedAlphabets[(alphabets[character]+shiftKey)%26]
        return cipherText
    def Decrypt(cipherText:str,shiftkey:int)->str:
        alphabets: Dict[str, int] = {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6,
                                    'H': 7, 'I': 8, 'J': 9, 'K': 10, 'L': 11, 'M': 12, 'N': 13,
                                    'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20,
                                    'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25}
        indexBasedAlphabets: Dict[int, str] = { 0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F',
                                                6: 'G', 7: 'H', 8: 'I', 9: 'J', 10: 'K', 11: 'L',
                                                12: 'M', 13: 'N', 14: 'O', 15: 'P', 16: 'Q', 17: 'R',
                                                18: 'S', 19: 'T', 20: 'U', 21: 'V', 22: 'W', 23: 'X',
                                                24: 'Y', 25: 'Z'}
        plainText:str=''
        for character in cipherText:
            if character.islower():
                plainText+=indexBasedAlphabets[(alphabets[character.upper()]-shiftkey)%26].lower()
            else:
                plainText+=indexBasedAlphabets[(alphabets[character]-shiftkey)%26]
        return plainText
class vigenereCipher:
    def __init__(self):
        self._lookupTable:List[List[str]]=self.initializeTable()    
    def initializeTable(self)->List[List[str]]:
        table:List[List[str]]=[]
        for i in range(26):
            row:List[str]=[]
            for j in range(26):
                row.append(chr((i+j)%26+65))
            table.append(row)
        return table            
    def Encrypt(self,plaintext:str,key:str)->str:
        keyWord:str=key
        i:int=0
        while len(keyWord)!=len(plaintext):
            keyWord+=key[i%len(key)]
            i+=1
        ciphertext:str=''
        for i in range(len(plaintext)):
            ciphertext+=chr((((ord(plaintext[i])-ord('A'))+(ord(keyWord[i])-ord('A')))%26)+65)
        return ciphertext
    def Decrypt(self,ciphertext:str,key:str)->str:
        keyWord:str=key
        i:int=0
        while len(keyWord)!=len(ciphertext):
            keyWord+=key[i%len(key)]
            i+=1
        plaintext:str=''
        for i in range(len(ciphertext)):
            plaintext+=chr((((ord(ciphertext[i])-ord('A'))-(ord(keyWord[i])-ord('A')))%26)+65)
        return plaintext
class MonoalphabeticCipher:
    def __init__(self):
        self._encryptTable:Dict[str,str]={}
        self._decryptTable:Dict[str,str]={}
        self.initializeTable()
    def initializeTable(self):
        key = "QWERTYUIOPASDFGHJKLZXCVBNM"
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self._encryptTable=dict(zip(alphabet,key))
        self._decryptTable=dict(zip(key,alphabet))
    def Encrypt(self,plaintext:str)->str:
        cipher:str=''
        for character in plaintext:
            cipher+=self._encryptTable[character]
        return cipher
    def Decrypt(self,ciphertext:str)->str:
        plaintext:str=''
        for character in ciphertext:
            plaintext+=self._decryptTable[character]
        return plaintext
class RailfenceCipher:
    def Encrypt(self,plaintext:str,rail:int)->str:
        rails:List[List[str]]=[[] for i in range(rail)]
        cipher:str=''
        plaintext+=''.join(['@' for i in range(rail-(len(plaintext)%rail))])
        for i in range(len(plaintext)):
            rails[i%rail].append(plaintext[i])
        for row in rails:
            cipher+=''.join(row)
        return cipher
    def Decrypt(self, ciphertext: str, rail: int) -> str:
        plaintext: str = ''
        sections: int = len(ciphertext) // rail

        for i in range(sections):
            for j in range(rail):
                plaintext += ciphertext[i + j * sections]

        res: str = ''.join([ch for ch in plaintext if ch != '@'])
        return res
class ROT13:
    def __init__(self):
        self.encryptMap:Dict[str,str]={}
        self.decryptMap:Dict[str,str]={}
        self.initialize()
    def initialize(self):
        set1:str = "ABCDEFGHIJKLM"
        set2:str=  "NOPQRSTUVWXYZ"
        self.encryptMap=dict(zip(set1,set2))
        self.decryptMap=dict(zip(set2,set1))
    def Encrypt(self,plaintext:str)->str:
        ciphertext:str=''
        for character in plaintext:
            if character.isalpha():
                ciphertext+=self.encryptMap[character]
            else:
                ciphertext+=character
        return ciphertext
    def Decrypt(self,ciphertext:str)->str:
        plaintext:str=''
        for character in ciphertext:
            if character.isalpha():
                plaintext+=self.decryptMap[character]
            else:
                plaintext+=character
        return plaintext
class Atbash:
    def __init__(self):
        self.table:Dict[int,str]={}
        self.initialize()
    def initialize(self)->None:
        alphabets: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        digits:List[int]=[i for i in range(26)]
        self.table = dict(zip(digits, alphabets))
    def Encrypt(self,plaintext:str)->str:
        ciphertext:str=''
        for character in plaintext:
            if character.isalpha():
                if character.isupper():
                    ciphertext+=self.table[25-(ord(character)-65)]
                else:
                    ciphertext+=self.table[25-(ord(character.upper())-65)].lower()
            else:
                ciphertext+=character
        return ciphertext
    def Decrypt(self,ciphertext:str)->str:
        plaintext:str=''
        for character in ciphertext:
            if character.isalpha():
                if character.isupper():
                    plaintext+=self.table[25-(ord(character)-65)]
                else:
                    plaintext+=self.table[25-(ord(character.upper())-65)].lower()
            else:
                plaintext+=character
        return plaintext
class PolyalphabeticCipher:
    def __init__(self):
        self.indexBasedTable:Dict[int,str]={}
        self.alphaBasedTable:Dict[str,int]={}
        self.initialize()
    def initialize(self):
        alphabets: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        digits:List[int]=[i for i in range(26)]
        self.indexBasedTable = dict(zip(digits, alphabets))
        self.alphaBasedTable=dict(zip(alphabets,digits))
    def Encrypt(self,plaintext:str,key:str)->str:
        keyWord:str=copy.copy(key)
        if len(plaintext)>len(key):
            iterator:int=0
            while len(keyWord)!=len(plaintext):
                keyWord+=plaintext[iterator]
                iterator+=1
        cipher:str=''
        for i in range(len(plaintext)):
            cipher+=self.indexBasedTable[(self.alphaBasedTable[plaintext[i]]+self.alphaBasedTable[keyWord[i]])%26]
        return cipher
    def Decrypt(self,ciphertext:str,key:str)->str:
        keyWord:str=copy.copy(key)
        plaintext:str=''
        for i in range(len(ciphertext)):
            nextKeyLetter:str=self.indexBasedTable[(self.alphaBasedTable[ciphertext[i]]-self.alphaBasedTable[keyWord[i]])%26]
            keyWord+=nextKeyLetter
            plaintext+=nextKeyLetter
        return plaintext
class Playfair:
    def PreprocessingOfKeytext(self,keytext:str)->str:
        tempText1:str=keytext.upper().replace('J','I')
        temptext2:str=''.join([ch for ch in tempText1 if ch.isalpha()])
        return temptext2
    def ConverttoDigrams(self,plaintext:str)->List[List[str]]:
        listPlaintext:List[str]=list(plaintext)
        for i in range(len(listPlaintext)-1):
            if listPlaintext[i]==listPlaintext[i+1]:
                listPlaintext.insert(i+1,'X')
        if len(listPlaintext)%2!=0:
            listPlaintext.append('X')
        digrams:List[List[str]]=[[listPlaintext[i],listPlaintext[i+1]] for i in range(0,len(listPlaintext),2)]
        return digrams
    def PrepareMatrix(self,key:str)->List[List[str]]:
        matrix:List[List[str]]=[]
        unique_ordered_key:str="".join(dict.fromkeys(key))
        alphabets:str="ABCDEFGHIKLMNOPQRSTUVWXYZ"
        alpha_list:List[str]=list(alphabets)
        for ch in unique_ordered_key:
            alpha_list.remove(ch)
        matrix_enteries:str=unique_ordered_key+''.join(alpha_list)        
        for i in range(5):
            row:List[str]=[]
            for j in range(i*5,i*5+5):
                row.append(matrix_enteries[j])
            matrix.append(row)
        return matrix
    def PrepareTheEncryptedPlayground(self,digrams:List[List[str]],matrix:List[List[str]])->str:
        ciphertext:str=''
        for pair in digrams:
            indexOfCharacter1:Tuple[int,int]=(-1,-1)
            indexofCharacter2:Tuple[int,int]=(-1,-1)
            for i in range(5):
                if indexOfCharacter1[0]==-1 or indexofCharacter2[0]==-1:
                    for index,ch in enumerate(matrix[i]):
                        if ch==pair[0]:
                            indexOfCharacter1=(i,index)
                        if ch==pair[1]:
                            indexofCharacter2=(i,index)
                else:
                    break
            if indexOfCharacter1[0]==indexofCharacter2[0]:
                letter1:str=matrix[indexOfCharacter1[0]][(indexOfCharacter1[1]+1)%5]
                letter2:str=matrix[indexofCharacter2[0]][(indexofCharacter2[1]+1)%5]
                ciphertext+=letter1+letter2
            elif indexOfCharacter1[1]==indexofCharacter2[1]:
                letter1:str=matrix[(indexOfCharacter1[0]+1)%5][indexOfCharacter1[1]]
                letter2:str=matrix[(indexofCharacter2[0]+1)%5][indexofCharacter2[1]]
                ciphertext+=letter1+letter2
            else:
                letter1:str=matrix[indexOfCharacter1[0]][indexofCharacter2[1]]
                letter2:str=matrix[indexofCharacter2[0]][indexOfCharacter1[1]]
                ciphertext+=letter1+letter2
        return ciphertext
    def PrepareTheDecryptedPlayground(self,digrams:List[List[str]],matrix:List[List[str]])->str:
        plaintext:str=''
        for pair in digrams:
            indexOfCharacter1:Tuple[int,int]=(-1,-1)
            indexofCharacter2:Tuple[int,int]=(-1,-1)
            for i in range(5):
                if indexOfCharacter1[0]==-1 or indexofCharacter2[0]==-1:
                    for index,ch in enumerate(matrix[i]):
                        if ch==pair[0]:
                            indexOfCharacter1=(i,index)
                        if ch==pair[1]:
                            indexofCharacter2=(i,index)
                else:
                    break
            if indexOfCharacter1[0]==indexofCharacter2[0]:
                letter1:str=matrix[indexOfCharacter1[0]][(indexOfCharacter1[1]-1+5)%5]
                letter2:str=matrix[indexofCharacter2[0]][(indexofCharacter2[1]-1+5)%5]
                plaintext+=letter1+letter2
            elif indexOfCharacter1[1]==indexofCharacter2[1]:
                letter1:str=matrix[(indexOfCharacter1[0]-1+5)%5][indexOfCharacter1[1]]
                letter2:str=matrix[(indexofCharacter2[0]-1+5)%5][indexofCharacter2[1]]
                plaintext+=letter1+letter2
            else:
                letter1:str=matrix[indexOfCharacter1[0]][indexofCharacter2[1]]
                letter2:str=matrix[indexofCharacter2[0]][indexOfCharacter1[1]]
                plaintext+=letter1+letter2
        return plaintext
    def Encrypt(self,plaintext:str,key:str)->str:
        k:str=self.PreprocessingOfKeytext(key)
        p:str=self.PreprocessingOfKeytext(plaintext)
        matrix:List[List[str]]=self.PrepareMatrix(k)
        digrams:List[List[str]]=self.ConverttoDigrams(p)
        return self.PrepareTheEncryptedPlayground(digrams,matrix)
    def Decrypt(self,ciphertext:str,key:str)->str:
        k:str=self.PreprocessingOfKeytext(key)
        matrix:List[List[str]]=self.PrepareMatrix(k)
        digrams:List[List[str]]=[[ciphertext[i],ciphertext[i+1]] for i in range(0,len(ciphertext),2)]
        return self.PrepareTheDecryptedPlayground(digrams,matrix)
class HillCipher:
    def __init__(self):
        self.indexBasedTable:Dict[int,str]={}
        self.alphaBasedTable:Dict[str,int]={}
        self.initialize()
    def initialize(self):
        alphabets: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        digits:List[int]=[i for i in range(26)]
        self.indexBasedTable = dict(zip(digits, alphabets))
        self.alphaBasedTable=dict(zip(alphabets,digits))
    def generateRandomMatrix(self,order:int,rangeStarter:int,rangeEnd)->List[List[int]]:
        keyMatrix:List[List[int]]=[]
        for i in range(order):
            row:List[int]=[]
            for j in range(order):
                row.append(random.randint(rangeStarter,rangeEnd))
            keyMatrix.append(row)
        return keyMatrix
    def PreprocessingOfPlaintext(self,plaintext:str)->str:
        tempText1:str=plaintext.upper()
        temptext2:str=''.join([ch for ch in tempText1 if ch.isalpha()])
        return temptext2
    def cal_gcd(self,dividend:int,divisor:int)->int:
        if divisor==0:
            return dividend
        return self.cal_gcd(divisor,dividend%divisor)
    def orderOneMatrix(self,matrix:List[List])->int:
        return matrix[0][0]
    def orderTwoMatrix(self,matrix:List[List[int]])->int:
        return (matrix[0][0]*matrix[1][1])-(matrix[1][0]*matrix[0][1])
    def orderThreematrix(self,matrix:List[List[int]])->int:
        order:int=len(matrix)
        determinant:int=0
        for i in range(1):
            for j in range(order):
                element:int=matrix[i][j]
                sign:int=1
                if (i+j)%2!=0:
                    sign=-1
                subDeterminant:int=self.orderTwoMatrix(self.getSubMatrix(matrix,i,j))
                determinant+=element*sign*subDeterminant
        return determinant
    def getSubMatrix(self,matrix:List[List[int]],skipRow:int,skipColumn:int)->int:
        order:int=len(matrix)
        subMatrix:List[List[int]]=[]
        for i in range(order):
            if i==skipRow:
                continue
            row:List[int]=[]
            for j in range(order):
                if j!=skipColumn:
                    row.append(matrix[i][j])
            subMatrix.append(row)
        return subMatrix
    def Determinant(self,matrix:List[List[int]])->int:
        if len(matrix)==1:
            return matrix[0][0]
        if len(matrix)==2:
            return (matrix[0][0]*matrix[1][1])-(matrix[1][0]*matrix[0][1])
        else:
            currentDeterminant:int=0
            for col in range(len(matrix)):
                subMatrix:List[List[int]]=self.getSubMatrix(matrix,0,col)
                element:int=matrix[0][col]
                sign:int=1 if col%2==0 else -1
                currentDeterminant+=sign*element*self.Determinant(subMatrix)
            return currentDeterminant
    def isInvertible(self,matrix:List[List[int]])->bool:
        det:int=self.Determinant(matrix)
        det=det+26 if det<0 else det
        if self.cal_gcd(det,26)==1:
            return True
        return False
    def generateRandomMatrixThatisInvertible(self,order:int,rangeStarter:int,rangeEnd:int)->List[List[int]]:
        flag:bool=False
        mat:List[List[int]]=[]
        while flag is not True:
            mat=self.generateRandomMatrix(order,rangeStarter,rangeEnd)
            flag=True if self.isInvertible(mat) else False
        return mat
    def getPadsForPlaintext(self,plaintext:str,matrix:List[List[int]])->List[str]:
        padSize:int=len(matrix)
        pt:str=self.PreprocessingOfPlaintext(plaintext)
        if len(pt)%padSize!=0:
            pt+="".join(['X' for _ in range(padSize-(len(pt)%padSize))])
        pads:List[str]=[]
        for i in range(0,len(pt),padSize):
            pad:str=''
            for j in range(padSize):
                pad+=pt[i+j]
            pads.append(pad)
        return pads
    def Encrypt(self,plaintext:str,keymatrix:List[List[int]])->str:
        plaintextRows:List[str]=self.getPadsForPlaintext(plaintext,keymatrix)
        cipher:str=''
        for i in range(len(plaintextRows)):
            cipherpad:str=''
            for j in range(len(plaintextRows[i])):
                cipherLetter:int=0
                for k in range(len(keymatrix)):
                    cipherLetter+=self.alphaBasedTable[plaintextRows[i][k]]*keymatrix[k][j]
                cipherpad+=self.indexBasedTable[cipherLetter%26]
            cipher+=cipherpad
        return cipher
    def Extended_gcd(self,a: int, b: int):
        if b == 0:
            return a, 1, 0   
        gcd, x1, y1 = self.Extended_gcd(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        return gcd, x, y
    def Mod_inverse(self,a: int, m: int):
        gcd, x, y = self.Extended_gcd(a, m)
        if gcd != 1:
            return None  
        return x % m
    def getTransposeOfMatrix(self,mat:List[List[int]])->List[List[int]]:
        return [[mat[j][i] for j in range(len(mat))] for i in range(len(mat))]
    def AdjointOfMatrix(self,matrix)->List[List[int]]:
        order:int=len(matrix)
        if order==1:
            return matrix
        elif order==2:
            mat:List[List[int]]=copy.deepcopy(matrix)
            mat[0][0]=matrix[1][1]
            mat[0][1]=-1*matrix[0][1]
            mat[1][1]=matrix[0][0]
            mat[1][0]=-1*matrix[1][0]
            #value = (value % 26 + 26) % 26
            mat[0][1]=(mat[0][1]%26+26)%26
            mat[1][0]=(mat[1][0]%26+26)%26
            return mat
        elif order>2:
            mat:List[List[int]]=[]
            for i in range(order):
                row:List[int]=[]
                for j in range(order):
                    submatrix:List[List[int]]=self.getSubMatrix(matrix,i,j)
                    determinant:int=self.Determinant(submatrix)
                    value:int=((-1)**(i+j))*determinant
                    value=((value % 26) + 26) % 26 if value<0 else value
                    row.append(value)
                mat.append(row)
            return self.getTransposeOfMatrix(mat)
        return None
    def InverseMod_26_Determinant(self,matrix:List[List[int]])->int:
        determinant:int=self.Determinant(matrix)
        determinant=(determinant+26)%26 if determinant<0 else determinant
        inverseOfDet:int=self.Mod_inverse(determinant,26)
        inverseOfDet=(inverseOfDet+26)%26 if inverseOfDet<0 else inverseOfDet
        if inverseOfDet is None:
            return None
        return inverseOfDet
    def getInversekeyMatrix(self,matrix:List[List[int]])->List[List[int]]:
        inverse:int=self.InverseMod_26_Determinant(matrix)
        adjointMatrix:List[List[int]]=self.AdjointOfMatrix(matrix)
        newMatrix:List[List[int]]=[]
        for i in range(len(matrix)):
            row:List[int]=[]
            for j in range(len(matrix)):
                value=(inverse*adjointMatrix[i][j])%26
                row.append(value)
            newMatrix.append(row)
        return newMatrix
    def Decrypt(self,ciphertext:str,keyMatrix:List[List[int]])->str:
        ciphertextRows:List[str]=self.getPadsForPlaintext(ciphertext,keyMatrix)
        inverseKeyMatrix:List[List[int]]=self.getInversekeyMatrix(keyMatrix)
        plaintext:str=''
        for i in range(len(ciphertextRows)):
            plaintextPad:str=''
            for j in range(len(ciphertextRows[i])):
                plainLetter:int=0
                for k in range(len(keyMatrix)):
                    plainLetter+=self.alphaBasedTable[ciphertextRows[i][k]]*inverseKeyMatrix[k][j]
                plaintextPad+=self.indexBasedTable[plainLetter%26]
            plaintext+=plaintextPad
        return plaintext
class DES:
    def __init__(self):
        self.shifts:List[int]=[ 1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
        self.permutationTable1:List[int]=[57, 49, 41, 33, 25, 17, 9, 1, 58, 50,
                                         42, 34, 26, 18, 10,  2, 59, 51, 43, 35, 27,19, 11,  3, 60, 52, 44, 36,63, 55, 47, 39, 31, 23, 15, 7, 62, 54, 46, 38, 30, 22, 14,  6, 61, 53, 45, 37, 29, 21, 13,  5, 28, 20, 12,  4]
        self.permutedChoice2table:List[int]=[13, 16, 10, 23, 0, 4, 2, 27, 14, 5, 20, 9,
                            22, 18, 11, 3, 25, 7, 15, 6, 26, 19, 12, 1,
                            40, 51, 30, 36, 46, 54, 29, 39, 50, 44, 32, 47,
                            43, 48, 38, 55, 33, 52, 45, 41, 49, 35, 28, 31]       
        self.initialPermutation:List[int]=[58, 50, 42, 34, 26, 18, 10,  2,
                60, 52, 44, 36, 28, 20, 12,  4,
                62, 54, 46, 38, 30, 22, 14,  6,
                64, 56, 48, 40, 32, 24, 16,  8,
                57, 49, 41, 33, 25, 17,  9,  1,
                59, 51, 43, 35, 27, 19, 11,  3,
                61, 53, 45, 37, 29, 21, 13,  5,
                63, 55, 47, 39, 31, 23, 15,  7
]
        self.expansionTable:List[int]=[ 31,  0,  1,  2,  3,  4,
                        3,  4,  5,  6,  7,  8,
                        7,  8,  9, 10, 11, 12,
                        11, 12, 13, 14, 15, 16,
                        15, 16, 17, 18, 19, 20,
                        19, 20, 21, 22, 23, 24,
                        23, 24, 25, 26, 27, 28,
                        27, 28, 29, 30, 31,  0]
        self.inverseinitialPermutationTable:List[int]=[39, 7, 47, 15, 55, 23, 63, 31,
                    38, 6, 46, 14, 54, 22, 62, 30,
                    37, 5, 45, 13, 53, 21, 61, 29,
                    36, 4, 44, 12, 52, 20, 60, 28,
                    35, 3, 43, 11, 51, 19, 59, 27,
                    34, 2, 42, 10, 50, 18, 58, 26,
                    33, 1, 41,  9, 49, 17, 57, 25,
                    32, 0, 40,  8, 48, 16, 56, 24]
        self.P_Box:List[int] = [
                            15, 6, 19, 20, 28, 11, 27, 16,
                            0, 14, 22, 25, 4, 17, 30, 9,
                            1, 7, 23, 13, 31, 26, 2, 8,
                            18, 12, 29, 5, 21, 10, 3, 24]       
        self.S1:List[List[int]] = [
            [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
            [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
            [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
            [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
        ]
        self.S2:List[List[int]] = [
            [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
            [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
            [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
            [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
        ]
        self.S3:List[List[int]] = [
            [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
            [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
            [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
            [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
        ]
        self.S4:List[List[int]] = [
            [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
            [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
            [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
            [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
        ]
        self.S5:List[List[int]] = [
            [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
            [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
            [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
            [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
        ]
        self.S6:List[List[int]] = [
            [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
            [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
            [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
            [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
        ]
        self.S7:List[List[int]] = [
            [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
            [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
            [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
            [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
        ]
        self.S8:List[List[int]] = [
            [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
            [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
            [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
            [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]
        ]
        self.s_boxes:List[List[List[int]]] = [self.S1, self.S2, self.S3, self.S4, self.S5, self.S6, self.S7, self.S8]
    def PermutedChoice1(self,key:List[int])->List[int]:
        return [key[self.permutationTable1[i]-1] for i in range(len(self.permutationTable1))]
    def LeftCircularShift(self,lists:Tuple[List[int],List[int]],shifts:int)->Tuple[List[int],List[int]]:
        leftCirculerShiftedArray1:List[int]=lists[0][shifts:]+lists[0][:shifts]
        leftCirculerShiftedArray2:List[int]=lists[1][shifts:]+lists[1][:shifts]
        return (leftCirculerShiftedArray1,leftCirculerShiftedArray2)
    def PermutedChoice2(self,lists:Tuple[List[int],List[int]])->List[int]:
        combinedArray:List[int]=lists[0]+lists[1]
        return [combinedArray[self.permutedChoice2table[i]] for i in range(len(self.permutedChoice2table))]
    def ConvertIntoBitsArray(self,text:str)->List[int]:
        bits:List[int]=[]
        bytesArray:List[int]=bytearray(text.encode('utf-8'))
        for byte in bytesArray:
            bits+=list(map(int,format(byte,'08b')))
        return bits
    def GenerateRoundKeys(self,text:str)->List[List[int]]:
        roundKeys:List[List[int]]=[]
        bitsArray:List[int]=self.ConvertIntoBitsArray(text)
        permutedArray:List[int]=self.PermutedChoice1(bitsArray)
        CD:Tuple[List[int],List[int]]=self.SplitIntoTwoHalves(permutedArray)
        for i in range(16):
            nextCD:Tuple[List[int],List[int]]=self.LeftCircularShift(CD,self.shifts[i])
            roundkey:List[int]=self.PermutedChoice2(nextCD)
            roundKeys.append(roundkey)
            CD=nextCD
        return roundKeys
    def InitialPermuatation(self,bitsArray:List[int])->List[int]:
        return [bitsArray[self.initialPermutation[i]-1] for i in range(len(self.initialPermutation))]
    def SplitIntoTwoHalves(self,bitsArray:List[int])->Tuple[List[int],List[int]]:
        list1:List[int]=[bitsArray[i] for i in range(len(bitsArray)//2)]
        list2:List[int]=[bitsArray[i] for i in range(len(bitsArray)//2,len(bitsArray))]
        return (list1,list2)
    def ExpansionPermutation(self,bitsArray:List[int])->List[int]:
        return [bitsArray[self.expansionTable[i]] for i in range(len(self.expansionTable))]
    def XOR(self,list1:List[int],list2:List[int])->List[int]:
        return [0  if list1[i]==list2[i] else 1 for i in range(len(list1))]
    def InverseInitialPermutation(self,bitsArray:List[int])->List[int]:
        return [bitsArray[self.inverseinitialPermutationTable[i]]  for i in range(len(self.inverseinitialPermutationTable))]
    def P_Permutation(self,bitsArray:List[int])->List[int]:
         return [bitsArray[self.P_Box[i]] for i in range(len(self.P_Box))]
    def ConvertBitsIntoBatches(self,bitsArray:List[int],batchSize:int)->List[List[int]]:
        return [[bitsArray[j] for j in range(i,i+batchSize)] for i in range(0,len(bitsArray),batchSize)]
    def ConvertBatchToIndexes(self,batch:List[int])->Tuple[int,int]:
        row:List[int]=[]
        row.append(batch[0])
        row.append(batch[-1])
        col:List[int]=[batch[i] for i in range(1,len(batch)-1)]
        rowIndex:int=int("".join(map(str,row)),2)
        colIndex:int=int("".join(map(str,col)),2)
        return (rowIndex,colIndex)
    def GetIndexesFor_SBOX(self,bitsArray:List[int])->List[Tuple[int,int]]:
        batches:List[List[int]]=self.ConvertBitsIntoBatches(bitsArray,6)
        indexes:List[Tuple[int,int]]=[]
        for batch in batches:
            indexes.append(self.ConvertBatchToIndexes(batch))
        return indexes
    def S_BOX_permutation(self,bitsArray:List[int])->List[int]:
        indexes:List[Tuple[int,int]]=self.GetIndexesFor_SBOX(bitsArray)
        output:List[int]=[]
        for i in range(8):
            value:int=self.s_boxes[i][indexes[i][0]][indexes[i][1]]
            value=value&0xF
            output+=list(map(int,format(value,'04b')))
        return output
    def Mangler_Function(self,bitsArray:List[int],roundkey:List[int])->List[int]:
        expandedBits:List[int]=self.ExpansionPermutation(bitsArray)
        xoredBits:List[int]=self.XOR(expandedBits,roundkey)
        subsitutedBits:List[int]=self.S_BOX_permutation(xoredBits)
        permutedBits:List[int]=self.P_Permutation(subsitutedBits)
        return permutedBits
    def CombineTwoHalves(self,left:List[int],right:List[int])->List[int]:
        return left+right
    def Swap_32_Bits(self,bitsArray:List[int])->List[int]:
        return bitsArray[len(bitsArray)//2:]+bitsArray[:len(bitsArray)//2]
    def Convert_64_BitsIntoText(self,bitsArray:List[int])->str:
        text:str=''
        for i in range(0,len(bitsArray),8):
            bits:List[int]=[]
            for j in range(i,i+8,1):
                bits.append(bitsArray[j])
            text+=chr(int("".join(map(str,bits)),2))
        return text
    def Encrypt(self,plaintext:str,key:str)->str:
        rounds:List[List[int]]=[]
        round_keys:List[List[int]]=self.GenerateRoundKeys(key)
        plaintext_Bits:List[int]=self.ConvertIntoBitsArray(plaintext)
        initially_Permuted_Array:List[int]=self.InitialPermuatation(plaintext_Bits)
        left_and_right:List[List[int],List[int]]=list(self.SplitIntoTwoHalves(initially_Permuted_Array))
        for i in range(len(round_keys)):
            outPutOfManglerFunction:List[int]=self.Mangler_Function(left_and_right[1],round_keys[i])
            temp:List[int]=left_and_right[1]
            left_and_right[1]=self.XOR(left_and_right[0],outPutOfManglerFunction)
            left_and_right[0]=temp
            rounds.append(self.CombineTwoHalves(left_and_right[0],left_and_right[1]))
        swapped_Bits:List[int]=self.Swap_32_Bits(rounds[-1])
        inversed_bits:List[int]=self.InverseInitialPermutation(swapped_Bits)
        cipher_bytes = self.BitsToBytes(inversed_bits)
        return cipher_bytes.hex()
    def BytesToBits(self, data: bytes) -> List[int]:
        bits = []
        for byte in data:
            bits.extend(list(map(int, format(byte, "08b"))))
        return bits
    def BitsToBytes(self, bits: List[int]) -> bytes:
        result = bytearray()
        for i in range(0, len(bits), 8):
            byte = int("".join(map(str, bits[i:i+8])), 2)
            result.append(byte)
        return bytes(result)
    def Decrypt(self,ciphertext:str,key:str)->str:
        cipher_bytes = bytes.fromhex(ciphertext)
        bitsArray = self.BytesToBits(cipher_bytes)
        rounds:List[List[int]]=[]
        round_keys:List[List[int]]=self.GenerateRoundKeys(key)
        initially_Permuted_Array:List[int]=self.InitialPermuatation(bitsArray)
        left_and_right:List[List[int],List[int]]=list(self.SplitIntoTwoHalves(initially_Permuted_Array))
        for i in range(len(round_keys)-1,-1,-1):
            outPutOfManglerFunction:List[int]=self.Mangler_Function(left_and_right[1],round_keys[i])
            temp:List[int]=left_and_right[1]
            left_and_right[1]=self.XOR(left_and_right[0],outPutOfManglerFunction)
            left_and_right[0]=temp
            rounds.append(self.CombineTwoHalves(left_and_right[0],left_and_right[1]))
        swapped_Bits:List[int]=self.Swap_32_Bits(rounds[-1])
        inversed_bits:List[int]=self.InverseInitialPermutation(swapped_Bits)
        plain_bytes = self.Convert_64_BitsIntoText(inversed_bits)
        return plain_bytes


class SHA_256:
    def __init__(self):
        self.inputMessage:str=''
        self.hashedMessage:str=''
        self.blocks_512:List[str]=[]
        self.blocks_32_ForEach512:List[List[str]]=[]
        self.H:List[int] = [
            0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
            0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
            ]
        
        self.K:List[int] = [
            0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 
            0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
            0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786,
            0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
            0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147,
            0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
            0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b,
            0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
            0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a,
            0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
            0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
            ]
        self.messages_64_Words_ForEach_512:List[List[str]]=[]

    def convertToBinary(self,message:str)->str:
        return ''.join(format(byte, '08b') for byte in message.encode('utf-8')) #this is for the characters greater then ASCII 127
        
    def convertTo512Multiple(self,bits:str)->str:
        lengthOfBits:int=len(bits)
        blockNumbers=(lengthOfBits+65+511)//512
        numberOfZerostoAdd:int=(blockNumbers*512)-(lengthOfBits+65)
        bits+='1'
        zeros:str='0'*numberOfZerostoAdd
        bits+=zeros
        bits+=format(lengthOfBits,'064b')
        return bits
    def make_512_Blocks(self,bits:str):
        lengthOfBits:int=len(bits)
        NumberOfblocks:int=lengthOfBits//512
        starter=0
        ender=512
        multiplier=1
        for i in range(NumberOfblocks):
            block:str=bits[starter:ender]
            self.blocks_512.append(block)
            starter=ender
            ender=(multiplier+1)*512
            multiplier+=1
    def make_32_Blocks_From_512_Blocks(self)->List[List[str]]:
        for block in self.blocks_512:
            temp_32_Bits_Array:List[str]=[]
            starter:int=0
            ender:int=32
            for _ in range(16):
                temp_32_block:str=block[starter:ender]
                temp_32_Bits_Array.append(temp_32_block)
                starter=ender
                ender+=32
            self.blocks_32_ForEach512.append(temp_32_Bits_Array)
        return self.blocks_32_ForEach512
    def right_rotate(self,number,shift)->int:
        return ((number >> shift) | (number << (32 - shift)) )& 0xFFFFFFFF
    def right_shift(self,number,shift)->int:
        return number>>shift
    def smallSigma_0(self,number)->int:
        return (self.right_rotate(number,7)^self.right_rotate(number,18)^self.right_shift(number,3))&0xFFFFFFFF
    def smallSigma_1(self,number)->int:
        return (self.right_rotate(number,17)^self.right_rotate(number,19)^self.right_shift(number,10))&0xFFFFFFFF
    def largeSigma_0(self,number)->int:
        return (self.right_rotate(number,2)^self.right_rotate(number,13)^self.right_rotate(number,22))&0xFFFFFFFF
    def largeSigma_1(self,number)->int:
        return (self.right_rotate(number,6)^self.right_rotate(number,11)^self.right_rotate(number,25))&0xFFFFFFFF
    def Ch(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(((~number_x)&0xFFFFFFFF) & number_z))&0xFFFFFFFF
    def Maj(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(number_x & number_z)^(number_y & number_z))&0xFFFFFFFF
    
    def messageScheduling(self):
        for i in range(len(self.blocks_32_ForEach512)):
            #print(f"The current {i} Block-512")
            current_Block_64_Words:List[str]=[]
            for j in range(len(self.blocks_32_ForEach512[i])):
                #print(f"This is the current block {j} : {self.blocks_32_ForEach512[i][j]}")
                current_Block_64_Words.append(self.blocks_32_ForEach512[i][j])
            for j in range(16,64):
                currentWord:str=''
                currentWordNumber=(self.smallSigma_1(int(current_Block_64_Words[j-2],2))+int(current_Block_64_Words[j-7],2)+self.smallSigma_0(int(current_Block_64_Words[j-15],2))+int(current_Block_64_Words[j-16],2))&0xFFFFFFFF
                currentWord=format(currentWordNumber,'032b')
                current_Block_64_Words.append(currentWord)
            self.messages_64_Words_ForEach_512.append(current_Block_64_Words) 
    
    def HashTheMessage(self,message:str)->List[int]:
        #clearing so that previous saved values reborn,this is only if same object used for multiple hashing
        self.blocks_512.clear()
        self.blocks_32_ForEach512.clear()
        self.messages_64_Words_ForEach_512.clear()
        self.H = [0x6a09e667, 0xbb67ae85,0x3c6ef372, 0xa54ff53a,0x510e527f, 0x9b05688c,0x1f83d9ab, 0x5be0cd19]
        #preprocessing of the message
        self.inputMessage=message
        bits:str=self.convertToBinary(self.inputMessage)
        bits_512_multiple:str=self.convertTo512Multiple(bits)
        self.make_512_Blocks(bits_512_multiple)
        self.make_32_Blocks_From_512_Blocks()
        self.messageScheduling()
        mainLoopCount:int=len(self.messages_64_Words_ForEach_512)
        for i in range(mainLoopCount):
            workingVariables:List[int]=self.H[:]
            #the inner loop is running from 0 to 63 , bcz it has 64 words , its obvious
            for j in range(len(self.messages_64_Words_ForEach_512[i])):
                a, b, c, d, e, f, g, h = workingVariables
                temp1:int=(h + self.largeSigma_1(e) + self.Ch(e, f, g) + self.K[j]+int(self.messages_64_Words_ForEach_512[i][j], 2)) & 0xFFFFFFFF
                temp2:int=(self.largeSigma_0(a) + self.Maj(a, b, c)) & 0xFFFFFFFF
                #variables asignment in each iteration
                workingVariables = [(temp1 + temp2) & 0xFFFFFFFF,a,b,c,(d + temp1) & 0xFFFFFFFF,e,f,g]
            for k in range(8):
                self.H[k] = (self.H[k] + workingVariables[k]) & 0xFFFFFFFF
            workingVariables=self.H[:]
        self.hashedMessage=''.join(f'{x:08x}' for x in self.H)
        return ''.join(f'{x:08x}' for x in self.H)

    def displayHash(self):
        print("\n" + "=" * 60)
        print("                     SHA-256 HASH")
        print("=" * 60)

        print("\nInternal Hash Values (H0 - H7):\n")

        for i, value in enumerate(self.H):
            print(f"H[{i}] = {value:08X}")

        digest = ''.join(f'{x:08x}' for x in self.H)

        print("\nFinal SHA-256 Digest:\n")
        print(digest)

        print("\nGrouped Digest:\n")

        for i in range(0, len(digest), 8):
            print(digest[i:i+8], end=' ')

        print("\n")
        print("=" * 60)


class SHA_512:
    def __init__(self):
        self.inputMessage:str=''
        self.hashedMessage:str=''
        self.blocks_1024:List[str]=[]
        self.blocks_64_ForEach1024:List[List[str]]=[]
        self.Mask = 0xFFFFFFFFFFFFFFFF
        self.H: List[int] = [0x6a09e667f3bcc908,0xbb67ae8584caa73b,0x3c6ef372fe94f82b,0xa54ff53a5f1d36f1,0x510e527fade682d1,0x9b05688c2b3e6c1f,0x1f83d9abfb41bd6b,0x5be0cd19137e2179]
        
        self.K: List[int] = [
            0x428a2f98d728ae22, 0x7137449123ef65cd,0xb5c0fbcfec4d3b2f, 0xe9b5dba58189dbbc,0x3956c25bf348b538, 0x59f111f1b605d019,
            0x923f82a4af194f9b, 0xab1c5ed5da6d8118,0xd807aa98a3030242, 0x12835b0145706fbe,0x243185be4ee4b28c, 0x550c7dc3d5ffb4e2,
            0x72be5d74f27b896f, 0x80deb1fe3b1696b1,0x9bdc06a725c71235, 0xc19bf174cf692694,0xe49b69c19ef14ad2, 0xefbe4786384f25e3,
            0x0fc19dc68b8cd5b5, 0x240ca1cc77ac9c65,0x2de92c6f592b0275, 0x4a7484aa6ea6e483,0x5cb0a9dcbd41fbd4, 0x76f988da831153b5,
            0x983e5152ee66dfab, 0xa831c66d2db43210,0xb00327c898fb213f, 0xbf597fc7beef0ee4,0xc6e00bf33da88fc2, 0xd5a79147930aa725,
            0x06ca6351e003826f, 0x142929670a0e6e70,0x27b70a8546d22ffc, 0x2e1b21385c26c926,0x4d2c6dfc5ac42aed, 0x53380d139d95b3df,
            0x650a73548baf63de, 0x766a0abb3c77b2a8,0x81c2c92e47edaee6, 0x92722c851482353b,0xa2bfe8a14cf10364, 0xa81a664bbc423001,
            0xc24b8b70d0f89791, 0xc76c51a30654be30,0xd192e819d6ef5218, 0xd69906245565a910,0xf40e35855771202a, 0x106aa07032bbd1b8,
            0x19a4c116b8d2d0c8, 0x1e376c085141ab53,0x2748774cdf8eeb99, 0x34b0bcb5e19b48a8,0x391c0cb3c5c95a63, 0x4ed8aa4ae3418acb,
            0x5b9cca4f7763e373, 0x682e6ff3d6b2b8a3,0x748f82ee5defb2fc, 0x78a5636f43172f60,0x84c87814a1f0ab72, 0x8cc702081a6439ec,
            0x90befffa23631e28, 0xa4506cebde82bde9,0xbef9a3f7b2c67915, 0xc67178f2e372532b,0xca273eceea26619c, 0xd186b8c721c0c207,
            0xeada7dd6cde0eb1e, 0xf57d4f7fee6ed178,0x06f067aa72176fba, 0x0a637dc5a2c898a6,0x113f9804bef90dae, 0x1b710b35131c471b,
            0x28db77f523047d84, 0x32caab7b40c72493,0x3c9ebe0a15c9bebc, 0x431d67c49c100d4c,0x4cc5d4becb3e42b6, 0x597f299cfc657e2a,
            0x5fcb6fab3ad6faec, 0x6c44198c4a475817]
        self.messages_80_Words_ForEach_1024:List[List[str]]=[]

    def convertToBinary(self,message:str)->str:
        return ''.join(format(byte, '08b') for byte in message.encode('utf-8')) #this is for the characters greater then ASCII 127
        
    def convertTo1024Multiple(self,bits:str)->str:
        lengthOfBits:int=len(bits)
        blockNumbers=(lengthOfBits+129+1023)//1024
        numberOfZerostoAdd:int=(blockNumbers*1024)-(lengthOfBits+129)
        bits+='1'
        zeros:str='0'*numberOfZerostoAdd
        bits+=zeros
        bits+=format(lengthOfBits,'0128b')
        return bits
    def make_1024_Blocks(self,bits:str):
        lengthOfBits:int=len(bits)
        NumberOfblocks:int=lengthOfBits//1024
        starter=0
        ender=1024
        multiplier=1
        for i in range(NumberOfblocks):
            block:str=bits[starter:ender]
            self.blocks_1024.append(block)
            starter=ender
            ender=(multiplier+1)*1024
            multiplier+=1
    def make_64_Blocks_From_1024_Blocks(self)->List[List[str]]:
        for block in self.blocks_1024:
            temp_64_Bits_Array:List[str]=[]
            starter:int=0
            ender:int=64
            for _ in range(16):
                temp_64_block:str=block[starter:ender]
                temp_64_Bits_Array.append(temp_64_block)
                starter=ender
                ender+=64
            self.blocks_64_ForEach1024.append(temp_64_Bits_Array)
        return self.blocks_64_ForEach1024
    def right_rotate(self,number,shift)->int:
        return ((number >> shift) | (number << (64 - shift)) )& self.Mask
    def right_shift(self,number,shift)->int:
        return number>>shift
    def smallSigma_0(self,number)->int:
        return (self.right_rotate(number,1)^self.right_rotate(number,8)^self.right_shift(number,7))&self.Mask
    def smallSigma_1(self,number)->int:
        return (self.right_rotate(number,19)^self.right_rotate(number,61)^self.right_shift(number,6))&self.Mask
    def largeSigma_0(self,number)->int:
        return (self.right_rotate(number,28)^self.right_rotate(number,34)^self.right_rotate(number,39))&self.Mask
    def largeSigma_1(self,number)->int:
        return (self.right_rotate(number,14)^self.right_rotate(number,18)^self.right_rotate(number,41))&self.Mask
    def Ch(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(((~number_x)&self.Mask) & number_z))&self.Mask
    def Maj(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(number_x & number_z)^(number_y & number_z))&self.Mask
    
    def messageScheduling(self):
        for i in range(len(self.blocks_64_ForEach1024)):
            #print(f"The current {i} Block-512")
            current_Block_80_Words:List[str]=[]
            for j in range(len(self.blocks_64_ForEach1024[i])):
                #print(f"This is the current block {j} : {self.blocks_32_ForEach512[i][j]}")
                current_Block_80_Words.append(self.blocks_64_ForEach1024[i][j])
            for j in range(16,80):
                currentWord:str=''
                currentWordNumber=(self.smallSigma_1(int(current_Block_80_Words[j-2],2))+int(current_Block_80_Words[j-7],2)+self.smallSigma_0(int(current_Block_80_Words[j-15],2))+int(current_Block_80_Words[j-16],2))&self.Mask
                currentWord=format(currentWordNumber,'064b')
                current_Block_80_Words.append(currentWord)
            self.messages_80_Words_ForEach_1024.append(current_Block_80_Words) 
    
    def HashTheMessage(self,message:str)->List[int]:
        #clearing so that previous saved values reborn,this is only if same object used for multiple hashing
        self.blocks_1024.clear()
        self.blocks_64_ForEach1024.clear()
        self.messages_80_Words_ForEach_1024.clear()
        self.H = [0x6a09e667f3bcc908,0xbb67ae8584caa73b,0x3c6ef372fe94f82b,0xa54ff53a5f1d36f1,0x510e527fade682d1,0x9b05688c2b3e6c1f, 0x1f83d9abfb41bd6b, 0x5be0cd19137e2179]
        #preprocessing of the message
        self.inputMessage=message
        bits:str=self.convertToBinary(self.inputMessage)
        bits_1024_multiple:str=self.convertTo1024Multiple(bits)
        self.make_1024_Blocks(bits_1024_multiple)
        self.make_64_Blocks_From_1024_Blocks()
        self.messageScheduling()
        mainLoopCount:int=len(self.messages_80_Words_ForEach_1024)
        for i in range(mainLoopCount):
            workingVariables:List[int]=self.H[:]
            #the inner loop is running from 0 to 80 , bcz it has 64 words , its obvious
            for j in range(len(self.messages_80_Words_ForEach_1024[i])):
                a, b, c, d, e, f, g, h = workingVariables
                temp1:int=(h + self.largeSigma_1(e) + self.Ch(e, f, g) + self.K[j]+int(self.messages_80_Words_ForEach_1024[i][j], 2)) & self.Mask
                temp2:int=(self.largeSigma_0(a) + self.Maj(a, b, c)) & self.Mask
                #variables asignment in each iteration
                workingVariables = [(temp1 + temp2) & self.Mask,a,b,c,(d + temp1) & self.Mask,e,f,g]
            for k in range(8):
                self.H[k] = (self.H[k] + workingVariables[k]) & self.Mask
            workingVariables=self.H[:]
        self.hashedMessage=''.join(f'{x:016x}' for x in self.H)
        return ''.join(f'{x:016x}' for x in self.H)

    def displayHash(self):
        print("\n" + "=" * 80)
        print("                               SHA-512 HASH")
        print("=" * 80)

        print("\nInternal Hash Values (H0 - H7):\n")

        for i, value in enumerate(self.H):
            print(f"H[{i}] = {value:016X}")

        digest = ''.join(f'{x:016x}' for x in self.H)

        print("\nFinal SHA-512 Digest:\n")
        print(digest)

        print("\nGrouped Digest:\n")

        for i in range(0, len(digest), 16):
            print(digest[i:i+16], end=' ')

            # Four 64-bit words per line
            if (i // 16 + 1) % 4 == 0:
                print()

        print("\n")
        print("=" * 80)

class SHA_384:
    def __init__(self):
        self.inputMessage:str=''
        self.hashedMessage:str=''
        self.blocks_1024:List[str]=[]
        self.blocks_64_ForEach1024:List[List[str]]=[]
        self.Mask = 0xFFFFFFFFFFFFFFFF
        self.H: List[int] = [0xcbbb9d5dc1059ed8,0x629a292a367cd507,0x9159015a3070dd17,0x152fecd8f70e5939,0x67332667ffc00b31,0x8eb44a8768581511,0xdb0c2e0d64f98fa7,0x47b5481dbefa4fa4]
        self.K: List[int] = [
            0x428a2f98d728ae22, 0x7137449123ef65cd,0xb5c0fbcfec4d3b2f, 0xe9b5dba58189dbbc,0x3956c25bf348b538, 0x59f111f1b605d019,
            0x923f82a4af194f9b, 0xab1c5ed5da6d8118,0xd807aa98a3030242, 0x12835b0145706fbe,0x243185be4ee4b28c, 0x550c7dc3d5ffb4e2,
            0x72be5d74f27b896f, 0x80deb1fe3b1696b1,0x9bdc06a725c71235, 0xc19bf174cf692694,0xe49b69c19ef14ad2, 0xefbe4786384f25e3,
            0x0fc19dc68b8cd5b5, 0x240ca1cc77ac9c65,0x2de92c6f592b0275, 0x4a7484aa6ea6e483,0x5cb0a9dcbd41fbd4, 0x76f988da831153b5,
            0x983e5152ee66dfab, 0xa831c66d2db43210,0xb00327c898fb213f, 0xbf597fc7beef0ee4,0xc6e00bf33da88fc2, 0xd5a79147930aa725,
            0x06ca6351e003826f, 0x142929670a0e6e70,0x27b70a8546d22ffc, 0x2e1b21385c26c926,0x4d2c6dfc5ac42aed, 0x53380d139d95b3df,
            0x650a73548baf63de, 0x766a0abb3c77b2a8,0x81c2c92e47edaee6, 0x92722c851482353b,0xa2bfe8a14cf10364, 0xa81a664bbc423001,
            0xc24b8b70d0f89791, 0xc76c51a30654be30,0xd192e819d6ef5218, 0xd69906245565a910,0xf40e35855771202a, 0x106aa07032bbd1b8,
            0x19a4c116b8d2d0c8, 0x1e376c085141ab53,0x2748774cdf8eeb99, 0x34b0bcb5e19b48a8,0x391c0cb3c5c95a63, 0x4ed8aa4ae3418acb,
            0x5b9cca4f7763e373, 0x682e6ff3d6b2b8a3,0x748f82ee5defb2fc, 0x78a5636f43172f60,0x84c87814a1f0ab72, 0x8cc702081a6439ec,
            0x90befffa23631e28, 0xa4506cebde82bde9,0xbef9a3f7b2c67915, 0xc67178f2e372532b,0xca273eceea26619c, 0xd186b8c721c0c207,
            0xeada7dd6cde0eb1e, 0xf57d4f7fee6ed178,0x06f067aa72176fba, 0x0a637dc5a2c898a6,0x113f9804bef90dae, 0x1b710b35131c471b,
            0x28db77f523047d84, 0x32caab7b40c72493,0x3c9ebe0a15c9bebc, 0x431d67c49c100d4c,0x4cc5d4becb3e42b6, 0x597f299cfc657e2a,
            0x5fcb6fab3ad6faec, 0x6c44198c4a475817]
        self.messages_80_Words_ForEach_1024:List[List[str]]=[]

    def convertToBinary(self,message:str)->str:
        return ''.join(format(byte, '08b') for byte in message.encode('utf-8')) #this is for the characters greater then ASCII 127
        
    def convertTo1024Multiple(self,bits:str)->str:
        lengthOfBits:int=len(bits)
        blockNumbers=(lengthOfBits+129+1023)//1024
        numberOfZerostoAdd:int=(blockNumbers*1024)-(lengthOfBits+129)
        bits+='1'
        zeros:str='0'*numberOfZerostoAdd
        bits+=zeros
        bits+=format(lengthOfBits,'0128b')
        return bits
    def make_1024_Blocks(self,bits:str):
        lengthOfBits:int=len(bits)
        NumberOfblocks:int=lengthOfBits//1024
        starter=0
        ender=1024
        multiplier=1
        for i in range(NumberOfblocks):
            block:str=bits[starter:ender]
            self.blocks_1024.append(block)
            starter=ender
            ender=(multiplier+1)*1024
            multiplier+=1
    def make_64_Blocks_From_1024_Blocks(self)->List[List[str]]:
        for block in self.blocks_1024:
            temp_64_Bits_Array:List[str]=[]
            starter:int=0
            ender:int=64
            for _ in range(16):
                temp_64_block:str=block[starter:ender]
                temp_64_Bits_Array.append(temp_64_block)
                starter=ender
                ender+=64
            self.blocks_64_ForEach1024.append(temp_64_Bits_Array)
        return self.blocks_64_ForEach1024
    def right_rotate(self,number,shift)->int:
        return ((number >> shift) | (number << (64 - shift)) )& self.Mask
    def right_shift(self,number,shift)->int:
        return number>>shift
    def smallSigma_0(self,number)->int:
        return (self.right_rotate(number,1)^self.right_rotate(number,8)^self.right_shift(number,7))&self.Mask
    def smallSigma_1(self,number)->int:
        return (self.right_rotate(number,19)^self.right_rotate(number,61)^self.right_shift(number,6))&self.Mask
    def largeSigma_0(self,number)->int:
        return (self.right_rotate(number,28)^self.right_rotate(number,34)^self.right_rotate(number,39))&self.Mask
    def largeSigma_1(self,number)->int:
        return (self.right_rotate(number,14)^self.right_rotate(number,18)^self.right_rotate(number,41))&self.Mask
    def Ch(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(((~number_x)&self.Mask) & number_z))&self.Mask
    def Maj(self,number_x,number_y,number_z)->int:
        return ((number_x & number_y)^(number_x & number_z)^(number_y & number_z))&self.Mask
    
    def messageScheduling(self):
        for i in range(len(self.blocks_64_ForEach1024)):
            #print(f"The current {i} Block-512")
            current_Block_80_Words:List[str]=[]
            for j in range(len(self.blocks_64_ForEach1024[i])):
                #print(f"This is the current block {j} : {self.blocks_32_ForEach512[i][j]}")
                current_Block_80_Words.append(self.blocks_64_ForEach1024[i][j])
            for j in range(16,80):
                currentWord:str=''
                currentWordNumber=(self.smallSigma_1(int(current_Block_80_Words[j-2],2))+int(current_Block_80_Words[j-7],2)+self.smallSigma_0(int(current_Block_80_Words[j-15],2))+int(current_Block_80_Words[j-16],2))&self.Mask
                currentWord=format(currentWordNumber,'064b')
                current_Block_80_Words.append(currentWord)
            self.messages_80_Words_ForEach_1024.append(current_Block_80_Words) 
    
    def HashTheMessage(self,message:str)->List[int]:
        #clearing so that previous saved values reborn,this is only if same object used for multiple hashing
        self.blocks_1024.clear()
        self.blocks_64_ForEach1024.clear()
        self.messages_80_Words_ForEach_1024.clear()
        self.H: List[int] = [0xcbbb9d5dc1059ed8,0x629a292a367cd507,0x9159015a3070dd17,0x152fecd8f70e5939,0x67332667ffc00b31,0x8eb44a8768581511,0xdb0c2e0d64f98fa7,0x47b5481dbefa4fa4]
        #preprocessing of the message
        self.inputMessage=message
        bits:str=self.convertToBinary(self.inputMessage)
        bits_1024_multiple:str=self.convertTo1024Multiple(bits)
        self.make_1024_Blocks(bits_1024_multiple)
        self.make_64_Blocks_From_1024_Blocks()
        self.messageScheduling()
        mainLoopCount:int=len(self.messages_80_Words_ForEach_1024)
        for i in range(mainLoopCount):
            workingVariables:List[int]=self.H[:]
            #the inner loop is running from 0 to 80 , bcz it has 64 words , its obvious
            for j in range(len(self.messages_80_Words_ForEach_1024[i])):
                a, b, c, d, e, f, g, h = workingVariables
                temp1:int=(h + self.largeSigma_1(e) + self.Ch(e, f, g) + self.K[j]+int(self.messages_80_Words_ForEach_1024[i][j], 2)) & self.Mask
                temp2:int=(self.largeSigma_0(a) + self.Maj(a, b, c)) & self.Mask
                #variables asignment in each iteration
                workingVariables = [(temp1 + temp2) & self.Mask,a,b,c,(d + temp1) & self.Mask,e,f,g]
            for k in range(8):
                self.H[k] = (self.H[k] + workingVariables[k]) & self.Mask
            workingVariables=self.H[:]
        self.hashedMessage=''.join(f'{x:016x}' for x in self.H[:6])
        return ''.join(f'{x:016x}' for x in self.H[:6])
    def displayHash(self):
        print("\n" + "=" * 80)
        print("                               SHA-512 HASH")
        print("=" * 80)

        print("\nInternal Hash Values (H0 - H7):\n")

        for i, value in enumerate(self.H):
            print(f"H[{i}] = {value:016X}")

        digest = ''.join(f'{x:016x}' for x in self.H)

        print("\nFinal SHA-512 Digest:\n")
        print(digest)

        print("\nGrouped Digest:\n")

        for i in range(0, len(digest), 16):
            print(digest[i:i+16], end=' ')

            # Four 64-bit words per line
            if (i // 16 + 1) % 4 == 0:
                print()

        print("\n")
        print("=" * 80)

