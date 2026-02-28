from typing import List,Tuple,Dict,Set
from winreg import ExpandEnvironmentStrings
from copy import copy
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



#text='BILAL GR'
text =input('Enter the Name :')
key='GHANIXXX'
d=DES()
ct=d.Encrypt(text,key)
print(f'Encrypte text :{ct}')
cipher_bytes = bytes.fromhex(ct)
bits = d.BytesToBits(cipher_bytes)
print(len(bits))
print(len(cipher_bytes))
print(f'original text :{d.Decrypt(ct,key)}')