import gzip
from graphx import Graph
import networkx as nx
import gc
import os

CACHE_DIR = 'cache'

ALL_GRAPHS = {
    # http://snap.stanford.edu/data/wiki-Vote.html
    'wiki': {
        'graph_file': 'wiki-Vote/wiki-Vote.txt.gz',
        'graph_nodes': 7115,
        'graph_edges': 103689,
        'lwcc_file': CACHE_DIR + '/' + 'wiki_lwcc.txt.gz',
        'lwcc_nodes': 7066,  # 99.31%
        'lwcc_edges': 103663,  # 99.97%
        'lscc_file': CACHE_DIR + '/' + 'wiki_lscc.txt.gz',
        'lscc_nodes': 1300,  # 18.3%
        'lscc_edges': 39456,  # 38.1%
    },
    # http://snap.stanford.edu/data/soc-Epinions1.html
    'epinions': {
        'graph_file': 'soc-Epinions1/soc-Epinions1.txt.gz',
        'graph_nodes': 75879,
        'graph_edges': 508837,
        'lwcc_file': CACHE_DIR + '/' + 'epinions_lwcc.txt.gz',
        'lwcc_nodes': 75877,  # 99.9974%
        'lwcc_edges': 508836,  # 99.9998%
        'lscc_file': CACHE_DIR + '/' + 'epinions_lscc.txt.gz',
        'lscc_nodes': 32223,  # 42.5%
        'lscc_edges': 443506,  # 87.2%
    },
    # http://snap.stanford.edu/data/egonets-Gplus.html
    'gplus': {
        'graph_file': 'ego-gplus/gplus_combined.txt.gz',
        'graph_nodes': 107614,
        'graph_edges': 13673453,
        'lwcc_file': CACHE_DIR + '/' + 'gplus_lwcc.txt.gz',
        'lwcc_nodes': 107614,  # 100%
        'lwcc_edges': 13673453,  # 100%
        'lscc_file': CACHE_DIR + '/' + 'gplus_lscc.txt.gz',
        'lscc_nodes': 69501,  # 64.58%
        'lscc_edges': 9168660,  # 67.05%
    },
    # http://snap.stanford.edu/data/soc-pokec.html
    'pokec': {
        'graph_file': 'soc-pokec/soc-pokec-relationships.txt.gz',
        'graph_nodes': 1632803,
        'graph_edges': 30622564,
        'lscc_file': CACHE_DIR + '/' + 'pokec_lscc.txt.gz',
        'lwcc_nodes': 1632803,  # 100%
        'lwcc_edges': 30622564,  # 100%
        'lwcc_file': CACHE_DIR + '/' + 'pokec_lwcc.txt.gz',
        'lscc_nodes': 1304537,  # 79,9%
        'lscc_edges': 29183655,  # 95,3%
    }
}


def _load_graph_from_tsv(file, separator='\t'):
    g = Graph()

    with gzip.open(file, 'r') as f:
        for line in f:
            line = line.decode('ascii').strip()
            if line.startswith('#'):  # skip comments
                continue

            v1, v2 = list(map(int, line.split(separator)))
            g.add_edge(v1, v2)

    return g


def load_graph(name, lwcc=False, lscc=False):
    if name not in ALL_GRAPHS:
        raise ValueError('Unknown graph name: ' + name)

    details = ALL_GRAPHS[name]

    if not lwcc and not lscc:
        graph_file = details['graph_file']
        expected_nodes = details['graph_nodes']
        expected_edges = details['graph_edges']
    elif lwcc:
        graph_file = details['lwcc_file']
        expected_nodes = details['lwcc_nodes']
        expected_edges = details['lwcc_edges']
    elif lscc:
        graph_file = details['lscc_file']
        expected_nodes = details['lscc_nodes']
        expected_edges = details['lscc_edges']
    else:
        raise ValueError('Only one of LWCC/LSCC (or none) can be selected')

    # Load graph
    graph = nx.read_edgelist(graph_file, nodetype=int, create_using=Graph())

    # verify dataset loaded correctly
    assert graph.number_of_nodes() == expected_nodes
    assert graph.number_of_edges() == expected_edges

    return graph


def precompute_connected_components(sel=None):
    for name in sel:
        if name not in ALL_GRAPHS:
            raise ValueError('Unknown graph name: ' + name)

        details = ALL_GRAPHS[name]
        graph = load_graph(name)
        print(name + ':', graph)

        lwcc = graph.lwcc()
        print(' - LWCC:', lwcc)
        assert lwcc.number_of_nodes() == details['lwcc_nodes']
        assert lwcc.number_of_edges() == details['lwcc_edges']
        nx.write_edgelist(lwcc, details['lwcc_file'], data=False,
                          delimiter='\t')
        del lwcc
        gc.collect()

        lscc = graph.lscc()
        print(' - LSCC:', lscc)
        assert lscc.number_of_nodes() == details['lscc_nodes']
        assert lscc.number_of_edges() == details['lscc_edges']
        nx.write_edgelist(lscc, details['lscc_file'], data=False,
                          delimiter='\t')
        del lscc
        gc.collect()


def main():
    # Create cache dir
    os.makedirs(CACHE_DIR, exist_ok=True)

    # LOAD GRAPHS
    precompute_connected_components([
       # 'wiki',
       # 'epinions',
       # 'gplus',
       # 'pokec',
    ])

    wiki_graph = load_graph('wiki')
    print('Wiki graph:', wiki_graph)

    wiki_lwcc = load_graph('wiki', lwcc=True)
    print('Wiki LWCC: ', wiki_lwcc)
    
    wiki_lscc = load_graph('wiki', lscc=True)
    print('Wiki LSCC: ', wiki_lscc)

    return 0


if __name__ == "__main__":
    main()
