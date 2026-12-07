from graph import Graph

G=Graph([1,2,3,4,5,6,7,8,9,10])
print(G.vertices)
G.add_edges({(1,2), (2,3), (3,4), (5,6), (9,8), (8,7)})
print(G.edges)

# Function that extends the stack with order in which vertices are visited
def LSCC_aux(G, v, visited, laux):
    # Mark the current node as visited
    visited[v]=True
    laux.append(v)
    #Recur for all the vertices adjacent to this vertex
    for i in G.adj(v):
        if(visited[i]==False):
            LSCC_aux(G, i, visited, laux)
        if(i==G.adj(v)[len(G.adj(v))-1]):
            return (laux, visited)

def stack_extend(G, v, visited, stack):
    # Mark the current node as visited 
    visited[v]=True
    # Add current vertex to the stack
    stack.append(v)
    #Recur for all the vertices adjacent to this vertex
    for i in G.adj(v):
        if(visited[i]==False):
            stack_extend(G, i, visited, stack)
        if(i==G.adj(v)[len(G.adj(v))-1]):
            return (stack, visited)

# Function that returns transpose of this graph
def get_transpose(G):
    Gaux=Graph(G.vertices(), [])
    # Recur for all the vertices adjacent to this vertex
    for i in G.vertices:
        for j in G.adj(i):
            Gaux.add_edge(j, i)
    return Gaux

# Function that finds the longest strongly connected component
def LSCC(G):
    stack=[]
    # Mark all the vertices as not visited (first DFS)
    visited=[False]*(G.count_vertices())
    # Extend stack with order in which vertices are visited
    for i in range(G.count_vertices()):
        if(visited[i]==False):
            res=stack_extend(G, i, visited, stack)
            stack=res[0]
            visited=res[1]
    # Create the reversed graph
    g=get_transpose(G)
    # Mark all the vertices as not visited (second DFS)
    visited=[False]*(G.count_vertices())
    # Create the list to keep the longest strongly connected component
    l=[]
    # Process all the vertices in order defined by stack
    while(stack):
        i=stack.pop()
        if(visited[i]==False):
            res=LSCC_aux(g, i, visited, [])
            comp=res[0]
            visited=res[1]
            if(len(comp)>len(l)):
                l=comp
    print(l)
    return l

LSCC(G)