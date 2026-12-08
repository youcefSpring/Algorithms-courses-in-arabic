SLUG = "binary_trees"
DIR = "14_binary_trees"
FOOT = "Binary trees"
TITLE = r"Binary Trees in C: \texttt{left}~~\texttt{right}~~traversals"
PRELUDE = """struct Tree { int value; struct Tree *left; struct Tree *right; };
struct Tree node1 = {1, NULL, NULL}, node6 = {6, NULL, NULL}, node14 = {14, NULL, NULL};
struct Tree node3 = {3, &node1, &node6}, node10 = {10, NULL, &node14};
struct Tree node8 = {8, &node3, &node10};
struct Tree *root = &node8;"""

SECTIONS = r"""
\sect{1. What is a binary tree?}
A \textbf{binary tree} is made of \textbf{nodes}. Each node holds a value and two pointers: \texttt{left} and
\texttt{right} (its \textbf{children}). The top node is the \textbf{root}; a node with no children is a \textbf{leaf};
an empty child is \texttt{NULL}. In a \textbf{binary search tree} (BST), smaller values go left and bigger values go right.
\par\medskip

\begin{minipage}{0.4\linewidth}
\centering
\begin{tikzpicture}[level distance=1.05cm,
  every node/.style={circle, draw=tealDeep, fill=tealTint, minimum size=0.75cm, font=\ttfamily},
  level 1/.style={sibling distance=2.6cm}, level 2/.style={sibling distance=1.3cm},
  edge from parent/.style={draw=tealDeep, thick}]
  \node {8}
    child {node {3} child {node {1}} child {node {6}}}
    child {node {10} child[missing] child {node {14}}};
\end{tikzpicture}
\end{minipage}%
\begin{minipage}{0.6\linewidth}
\begin{ccode}
struct Tree { int value;
  struct Tree *left; struct Tree *right; };
struct Tree node1 = {1, NULL, NULL},
  node6 = {6, NULL, NULL}, node14 = {14, NULL, NULL};
struct Tree node3 = {3, &node1, &node6},
  node10 = {10, NULL, &node14};
struct Tree node8 = {8, &node3, &node10};
struct Tree *root = &node8;
\end{ccode}
\end{minipage}

\sect{2. Traversals (ways to visit every node)}
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabular}{|p{2.2cm}|p{4.2cm}|p{4.6cm}|p{3.0cm}|}
  \hline
  \hd\textbf{Traversal} & \textbf{Order} & \textbf{Code idea} & \textbf{On the tree}\\ \hline
  Preorder  & node, left, right & print, then go left, go right & \texttt{8 3 1 6 10 14}\\ \hline
  Inorder   & left, node, right & go left, print, go right      & \texttt{1 3 6 8 10 14}\\ \hline
  Postorder & left, right, node & go left, go right, print      & \texttt{1 6 3 14 10 8}\\ \hline
\end{tabular}
\end{center}
Inorder on a BST gives the values \textbf{in increasing order}.

\sect{3. Good to know}
\begin{tightlist}
  \item Tree functions are naturally \textbf{recursive}: do the work for the node, then call the function on
        \texttt{left} and \texttt{right}. The base case is an empty tree: \lstinline`if (node == NULL) return ...;`
  \item The \textbf{height} is the number of nodes on the longest path from the root to a leaf (here 3).
  \item Nodes are ordinary variables (no \texttt{malloc}) so that we can focus on the links.
\end{tightlist}
"""

PRACTICE_TITLE = "4. Practice: what does each program print?"
INTRO = r"""
The tree of section 1 is written before \texttt{main}; calls are inside \lstinline`int main(void)`.
Write the exact output.
"""

PARTS = [
    ("Part A -- Follow the links", [
        'printf("%d %d", root->value, root->left->value);',
        'printf("%d", root->left->right->value);',
        '~printf("%d", root->right->left == NULL);',
        '~int biggest = root->right->right->value;\nint smallest = root->left->left->value;\nprintf("%d", biggest - smallest);',
    ]),
    ("Part B -- Traversals", [
        'void preorder(struct Tree *node) {\n  if (node == NULL) return;\n  printf("%d ", node->value);\n  preorder(node->left);\n  preorder(node->right);\n}\n---\npreorder(&node3);',
        'void inorder(struct Tree *node) {\n  if (node == NULL) return;\n  inorder(node->left);\n  printf("%d ", node->value);\n  inorder(node->right);\n}\n---\ninorder(&node10);',
        'void postorder(struct Tree *node) {\n  if (node == NULL) return;\n  postorder(node->left);\n  postorder(node->right);\n  printf("%d ", node->value);\n}\n---\npostorder(root);',
    ]),
    ("Part C -- Count and measure", [
        'int countNodes(struct Tree *node) {\n  if (node == NULL) return 0;\n  return 1 + countNodes(node->left) + countNodes(node->right);\n}\n---\nprintf("%d", countNodes(root));',
        'int countLeaves(struct Tree *node) {\n  if (node == NULL) return 0;\n  if (node->left == NULL && node->right == NULL) return 1;\n  return countLeaves(node->left) + countLeaves(node->right);\n}\n---\nprintf("%d", countLeaves(root));',
        '~int sum(struct Tree *node) {\n  if (node == NULL) return 0;\n  return node->value + sum(node->left) + sum(node->right);\n}\n---\nprintf("%d", sum(root));',
        'int height(struct Tree *node) {\n  if (node == NULL) return 0;\n  int left = height(node->left), right = height(node->right);\n  return 1 + (left > right ? left : right);\n}\n---\nprintf("%d", height(root));',
    ]),
    ("Part D -- Binary search tree", [
        'int contains(struct Tree *node, int wanted) {\n  if (node == NULL) return 0;\n  if (wanted == node->value) return 1;\n  if (wanted < node->value) return contains(node->left, wanted);\n  return contains(node->right, wanted);\n}\n---\nprintf("%d %d", contains(root, 6), contains(root, 7));',
        '~struct Tree *current = root;\nwhile (current->left != NULL) current = current->left;\nprintf("%d", current->value);',
        'void inorder(struct Tree *node) {\n  if (node == NULL) return;\n  inorder(node->left);\n  printf("%d ", node->value);\n  inorder(node->right);\n}\n---\nstruct Tree node7 = {7, NULL, NULL};\nnode6.right = &node7;\ninorder(root);',
    ]),
]
