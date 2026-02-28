
from re import split
from typing import List,Tuple,Dict
from xml.etree.ElementTree import TreeBuilder

def createGraph()->List[List[int]]:
    vertexes:int=int(input('Enter the number of vertexes :'))
    graph:List[List[int]]=[[] for _ in range(vertexes+1)]
    edges:int=int(input('Enter the edges :'))
    for i in range(edges):
        vertex1:int =int(input(f'Enter the vertex1 for edge{i+1}'))
        vertex2:int =int(input(f'Enter the vertex2 for edge{i+1}'))
        if vertex1<1 or vertex1>vertexes or vertex2<1 or vertex2>vertexes:
            print('Invalid vertex ')
            continue
        graph[vertex1].append(vertex2)
        graph[vertex2].append(vertex1)
    return graph
def createGraphy()->Tuple[List[List[int]],List[bool]]:
    vertexes:int=int(input('Enter the number of vertexes :'))
    graph:List[List[int]]=[[] for _ in range(vertexes+1)]
    visited:List[bool]=[False for _ in range(vertexes+1)]
    edges:int=int(input('Enter the edges :'))
    for i in range(edges):
        vertex1,vertex2=map(int,input(f'Enter the vertexes for the edge{i+1} :').split())
        if vertex1<1 or vertex1>vertexes or vertex2<1 or vertex2>vertexes:
            print('Invalid vertex ')
            continue
        graph[vertex1].append(vertex2)
        graph[vertex2].append(vertex1)
    return (graph,visited)
def DisplayGraph(graph:List[List[int]]):
    for i in range(1,len(graph)):
        print(f'Edge {i} -> connections {graph[i]}')
def DFS(vertex:int,graph:List[List[int]],visited:List[bool]):
    visited[vertex]=True
    for child in graph[vertex]:
        print(f'parent {vertex} child {child}')
        if visited[child]==True:
            continue
        DFS(child,graph,visited)
def DFSdict(vertex:int,graph:List[List[int]],visited:List[bool],mpp:Dict[int,List[int]])->Dict[int,List[int]]:
    visited[vertex]=True
    if vertex not in mpp:
        mpp[vertex]=[]
    for child in graph[vertex]:
        mpp[vertex].append(child)
        if visited[child]==True:
            continue
        DFSdict(child,graph,visited,mpp)
    return mpp
def GiveSortedMap(mpp:Dict[int,List[int]])->Dict[int,List[int]]:
    return dict(sorted(mpp.items(),key=lambda x:x[0]))

class treenode:
    def __init__(self,value=None):
        self.value=value
        self.left=None
        self.right=None

[3,5,2,9,12,5,23,23]
#leaf nodes
n1=treenode(3)
n2=treenode(5)
n3=treenode(2)
n4=treenode(9)
n5=treenode(12)
n6=treenode(5)
n7=treenode(23)
n8=treenode(23)
#depth 2
m1=treenode()
m1.left=n1
m1.right=n2
m2=treenode()
m2.left=n3
m2.right=n4
m3=treenode()
m3.left=n5
m3.right=n6
m4=treenode()
m4.left=n7
m4.right=n8
#depth 1
min1=treenode()
min1.left=m1
min1.right=m2
min2=treenode()
min2.left=m3
min2.right=m4
#depth 0
root=treenode()
root.left=min1
root.right=min2

def minimax(node:treenode,depth:int)->int:
    if node.left==None and node.right==None:
        return node.value

    if depth%2==0:
        return max(minimax(node.left,depth+1),minimax(node.right,depth+1))
    else:
        return min(minimax(node.left,depth+1),minimax(node.right,depth+1))
def miniMax(node:treenode,depth:int,isMax:bool)->int:
    if depth==0:
        return node.value
    if isMax:
        return max(miniMax(node.left,depth-1,False),miniMax(node.right,depth-1,False))
    else:
        return min(miniMax(node.left,depth-1,True),miniMax(node.right,depth-1,True))


leftSubTree:int=minimax(root.left,0)
rightSubTree:int=minimax(root.right,0)
print('The output of task 2')
print(f'The left subtree best choice :{leftSubTree}')
print(f'The right subtree best choice :{rightSubTree}')


left:int=miniMax(root.left,2,True)
right:int=miniMax(root.right,2,True)

print('The output of task 3')
print(f'The left subtree best choice :{left}')
print(f'The right subtree best choice :{right}')

