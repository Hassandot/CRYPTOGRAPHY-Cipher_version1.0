from importlib.resources import read_binary
from typing import List
# masks
# 0xFF ->8
# 0xFFFF -> 16
# 0xFFFFFFFF ->32
# 0xFFFFFFFFFFFFFFFF ->64

number:int=16
#print(bin(number))
#print(format(16,'08b'))

# text="Hello"
# bytesArrays=bytearray(text.encode('utf-8'))
# bitsArraysForEachByte:List[List[int]]=[]
# for byte in bytesArrays:
#     bits:List[int]=list(map(int,format(byte,'08b')))
#     bitsArraysForEachByte.append(bits)

# for arr in bitsArraysForEachByte:
#    print(arr)


number=14
#print(bits)
# bits=format(number,'08b')
# print(bits)

#print(int(bits,2))
bits=[1,1,1,1,1,1,1,1]
row:List[int]=[]
row.append(bits[0])
row.append(bits[-1])
col:List[int]=[]
for i in range(1,5):
    col.append(bits[i])
print(f'the row is :{int("".join(map(str,row)),2)}')
print(f'the col is :{int("".join(map(str,col)),2)}')

