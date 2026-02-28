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



