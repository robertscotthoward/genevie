from ete3 import Tree
import urllib.request
import os

def create_human_phylogeny():
    """Create a phylogenetic tree showing H. sapiens in context with related species"""
    
    # Create a simple phylogenetic tree in Newick format
    # This represents H. sapiens and closely related species/subspecies
    newick_tree = """
    (
        (
            (H_sapiens_sapiens:0.001, H_sapiens_neanderthalensis:0.001)H_sapiens:0.04,
            H_erectus:0.15
        )Homo:0.5,
        (
            (P_troglodytes:0.1, P_paniscus:0.1)Pan:0.5,
            G_gorilla:0.6
        )African_apes:1.0
    )Hominidae:2.0;
    """
    
    # Load the tree
    tree = Tree(newick_tree, format=1)
    
    # Display the tree in ASCII format
    print("Phylogenetic tree of H. sapiens and related species:")
    print(tree.get_ascii(show_internal=True))
    
    # Print some information about the tree
    print("\nTree information:")
    print(f"Number of leaves: {len(tree)}")
    print(f"Tree is rooted: {tree.is_root()}")
    
    # Print information about each leaf
    print("\nLeaf nodes and their distances from root:")
    for leaf in tree:
        print(f"  {leaf.name}: distance = {leaf.get_distance(tree):.3f}")
    
    # Print internal node information
    print("\nInternal nodes:")
    for node in tree.traverse():
        if not node.is_leaf():
            children_names = [child.name for child in node.children if child.name]
            print(f"  {node.name if node.name else 'unnamed'}: children = {len(node.children)}")
    
    return tree


def main():
    create_human_phylogeny()


if __name__ == "__main__":
    main()
