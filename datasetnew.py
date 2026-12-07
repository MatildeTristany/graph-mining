import gzip
from networkx import Graph
from networkx import DiGraph


# http://snap.stanford.edu/data/wiki-Vote.html
GRAPH_WIKI_FILE = 'wiki-Vote/wiki-Vote.txt.gz'
GRAPH_WIKI_VERTICES = 7115
GRAPH_WIKI_EDGES = 103689
GRAPH_WIKI_LWCC_VERTICES = 7066  # 99.31%
GRAPH_WIKI_LWCC_EDGES = 103663  # 99.97%
GRAPH_WIKI_LSCC_VERTICES = 1300  # 18.3%
GRAPH_WIKI_LSCC_EDGES = 39456  # 38.1%

# http://snap.stanford.edu/data/soc-Epinions1.html
GRAPH_EPINIONS_FILE = 'soc-Epinions1/soc-Epinions1.txt.gz'
GRAPH_EPINIONS_VERTICES = 75879
GRAPH_EPINIONS_EDGES = 508837
GRAPH_EPINIONS_LWCC_VERTICES = 75877  # 99.9974%
GRAPH_EPINIONS_LWCC_EDGES = 508836  # 99.9998%
GRAPH_EPINIONS_LSCC_VERTICES = 32223  # 42.5%
GRAPH_EPINIONS_LSCC_EDGES = 443506  # 87.2%

# http://snap.stanford.edu/data/egonets-Gplus.html
GRAPH_GPLUS_FILE = 'ego-gplus/gplus_combined.txt.gz'
GRAPH_GPLUS_VERTICES = 107614
GRAPH_GPLUS_EDGES = 13673453
GRAPH_GPLUS_LWCC_VERTICES = 107614  # 100%
GRAPH_GPLUS_LWCC_EDGES = 13673453  # 100%
GRAPH_GPLUS_LSCC_VERTICES = 69501  # 64.58%
GRAPH_GPLUS_LSCC_EDGES = 9168660  # 67.05%

# http://snap.stanford.edu/data/soc-pokec.html
GRAPH_POKEC_FILE = 'soc-pokec/soc-pokec-relationships.txt.gz'
GRAPH_POKEC_VERTICES = 1632803
GRAPH_POKEC_EDGES = 30622564
GRAPH_POKEC_LWCC_VERTICES = 1632803  # 100%
GRAPH_POKEC_LWCC_EDGES = 30622564  # 100%
GRAPH_POKEC_LSCC_VERTICES = 1304537  # 79,9%
GRAPH_POKEC_LSCC_EDGES = 29183655  # 95,3%


def _load_digraph_from_tsv(file, separator='\t'):
    G = DiGraph()
    
    with gzip.open(file, 'r') as f:
        for line in f:
            line = line.decode('ascii').strip()
            if line.startswith('#'):  # skip comments
                continue
            
            v1, v2 = list(map(int, line.split(separator)))
            G.add_edge(v1,v2)
    
    return G

def _load_graph_from_tsv(file, separator='\t'):
    G = Graph()
    
    with gzip.open(file, 'r') as f:
        for line in f:
            line = line.decode('ascii').strip()
            if line.startswith('#'):  # skip comments
                continue
            
            v1, v2 = list(map(int, line.split(separator)))
            G.add_edge(v1,v2)
    
    return G

def load_wiki_graph():
    G = _load_graph_from_tsv(GRAPH_WIKI_FILE)
    diG = _load_digraph_from_tsv(GRAPH_WIKI_FILE)
    
    # verify dataset loaded correctly
    assert(len(G.nodes()) == GRAPH_WIKI_VERTICES)
    assert (len(G.edges()) == GRAPH_WIKI_EDGES)
    
    return G, diG


def load_epinions_graph():
    G = _load_graph_from_tsv(GRAPH_EPINIONS_FILE)
    diG = _load_digraph_from_tsv(GRAPH_EPINIONS_FILE)
    
    # verify dataset loaded correctly
    assert(len(G.nodes()) == GRAPH_EPINIONS_VERTICES)
    assert (len(G.edges()) == GRAPH_EPINIONS_EDGES)
    
    return G, diG


def load_gplus_graph():
    G = _load_graph_from_tsv(GRAPH_GPLUS_FILE, separator=' ')
    diG = _load_digraph_from_tsv(GRAPH_GPLUS_FILE, separator=' ')
    
    # verify dataset loaded correctly
    assert(len(G.nodes()) == GRAPH_GPLUS_VERTICES)
    assert (len(G.edges()) == GRAPH_GPLUS_EDGES)
    
    return G, diG


def load_pokec_graph():
    G = _load_graph_from_tsv(GRAPH_POKEC_FILE)
    diG = _load_digraph_from_tsv(GRAPH_POKEC_FILE)
    
    # verify dataset loaded correctly
    assert (len(G.nodes()) == GRAPH_POKEC_VERTICES)
    assert (len(G.edges()) == GRAPH_POKEC_EDGES)
    
    return G, diG


def main():
    # load graphs
    
    if True:
        g_wiki = load_wiki_graph()
        print('Wiki:', g_wiki)
        lwcc_wiki = g_wiki.lwcc()
        print(' - LWCC:', lwcc_wiki);
        assert lwcc_wiki.vertices_count == GRAPH_WIKI_LWCC_VERTICES
        assert lwcc_wiki.edges_count == GRAPH_WIKI_LWCC_EDGES
        lscc_wiki = g_wiki.lscc()
        print(' - LSCC:', lscc_wiki);
        assert lscc_wiki.vertices_count == GRAPH_WIKI_LSCC_VERTICES
        assert lscc_wiki.edges_count == GRAPH_WIKI_LSCC_EDGES
    
    if False:
        g_epinions = load_epinions_graph()
        print('Epinions:', g_epinions)
        lwcc_epinions = g_epinions.lwcc()
        print(' - LWCC:', lwcc_epinions);
        assert lwcc_epinions.vertices_count == GRAPH_EPINIONS_LWCC_VERTICES
        assert lwcc_epinions.edges_count == GRAPH_EPINIONS_LWCC_EDGES
        lscc_epinions = g_epinions.lscc()
        print(' - LSCC:', lscc_epinions);
        assert lscc_epinions.vertices_count == GRAPH_EPINIONS_LSCC_VERTICES
        assert lscc_epinions.edges_count == GRAPH_EPINIONS_LSCC_EDGES
    
    if False:
        g_gplus = load_gplus_graph()
        print('Google+:', g_gplus)
        lwcc_gplus = g_gplus.lwcc()
        print(' - LWCC:', lwcc_gplus);
        assert lwcc_gplus.vertices_count == GRAPH_GPLUS_LWCC_VERTICES
        assert lwcc_gplus.edges_count == GRAPH_GPLUS_LWCC_EDGES
        lscc_gplus = g_gplus.lscc()
        print(' - LSCC:', lscc_gplus);
        assert lscc_gplus.vertices_count == GRAPH_GPLUS_LSCC_VERTICES
        assert lscc_gplus.edges_count == GRAPH_GPLUS_LSCC_EDGES
    
    if False:
        g_pokec = load_pokec_graph()
        print('Pokec:', g_pokec)
        lwcc_pokec = g_pokec.lwcc()
        print(' - LWCC:', lwcc_pokec);
        assert lwcc_pokec.vertices_count == GRAPH_POKEC_LWCC_VERTICES
        assert lwcc_pokec.edges_count == GRAPH_POKEC_LWCC_EDGES
        lscc_pokec = g_pokec.lscc()
        print(' - LSCC:', lscc_gplus);
        assert lscc_pokec.vertices_count == GRAPH_POKEC_LSCC_VERTICES
        assert lscc_pokec.edges_count == GRAPH_POKEC_LSCC_EDGES
    

if __name__ == "__main__":
    main()
