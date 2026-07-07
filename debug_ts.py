import sys
import tree_sitter_ruby as tsruby
from tree_sitter import Language, Parser

language = Language(tsruby.language())
parser = Parser(language)

def print_tree(node, indent=0):
    t = node.text.decode('utf-8').replace('\n', '\\n')[:60]
    print(" " * indent + f"{node.type} [{t}] (named={node.is_named})")
    for child in node.children:
        print_tree(child, indent + 2)

# Read a snippet from stdin or arg
if len(sys.argv) > 1:
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        code = f.read().encode('utf-8')
else:
    code = sys.stdin.read().encode('utf-8')

tree = parser.parse(code)
print_tree(tree.root_node)
