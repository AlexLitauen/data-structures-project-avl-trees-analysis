"""A class representing a node in an AVL tree"""


class AVLNode(object):
    """Constructor, you are allowed to add more fields.

    @type key: int
    @param key: key of your node
    @type value: string
    @param value: data of your node
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        self.height = -1
        self.is_real = False

    """returns whether self is not a virtual node 

    @rtype: bool
    @returns: False if self is a virtual node, True otherwise.
    """

    def is_real_node(self):
        return self.is_real


"""
A class implementing an AVL tree.
"""


class AVLTree(object):
    """
    Constructor, you are allowed to add more fields.

    @type is_avl: boolean
    @param is_avl: If True then tree is AVL, otherwise it is just a "regular" binary search tree, without rotations.
    """

    def __init__(self, is_avl):
        self.is_avl = is_avl
        self.virtual_node = AVLNode(None, None) # Single shared virtual node for all leaves
        self.root = self.virtual_node
        self._size = 0

    """searches for a node in the dictionary corresponding to the key (starting at the root)

    @type key: int
    @param key: a key to be searched
    @rtype: (AVLNode,int)
    @returns: a tuple (x, search_time) where x is the node corresponding to key (or None if not found)
    and search_time is the search time, as defined and explained in the assignment.
    """

    def search(self, key):
        node = self.root
        search_time = 0
        
        while node.is_real_node():
            search_time += 1
            if key == node.key:
                return node, search_time
            elif key < node.key:
                node = node.left
            else:
                node = node.right

        return None, search_time + 1


    """inserts a new node into the dictionary with corresponding key and value (starting at the root)

    @type key: int
    @pre: key currently does not appear in the dictionary
    @param key: key of item that is to be inserted to self
    @type val: string
    @param val: the value of the item
    @rtype: (AVLNode,int,int,int)
    @returns: a 4-tuple (x, search_time, rotations, height_changes), where x is the new node
    and the other 3 return values are as defined and explained in the assignment.
    """

    def insert(self, key, val):
        new_node = AVLNode(key, val)
        new_node.left = self.virtual_node
        new_node.right = self.virtual_node
        new_node.is_real = True
        new_node.height = 0

        node = self.root
        parent = None
        search_time = 0

        while node.is_real_node():
            parent = node
            search_time += 1
            if key < node.key:
                node = node.left
            else:
                node = node.right
        
        search_time = 1 if parent is None else search_time + 1
        new_node.parent = parent
        if parent is None: # Tree was empty
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        self._size += 1

        if not self.is_avl:
            return new_node, search_time, 0, 0
        
        # Rebalance the tree starting from the parent of the new node up to the root
        rotations = 0
        height_changes = 0
        node = parent
        while node is not None:
            old_height = node.height
            new_height = 1 + max(node.left.height, node.right.height)
            balance_factor = node.left.height - node.right.height

            if abs(balance_factor) == 2: # Node is unbalanced, rebalance it
                r, _, _ = self._rebalance(node)
                rotations += r
                break # Only one rebalance is needed after insertion
            else: 
                if new_height != old_height:
                    height_changes += 1
                    node.height = new_height
                    node = node.parent # Continue up the tree to check if ancestors are unbalanced and update their heights
                else:
                    break # If the height did not change, no need to continue up the tree
        
        return new_node, search_time, rotations, height_changes

    """deletes node from the dictionary

    @type node: AVLNode
    @pre: node is a real pointer to a node in self
    """

    def delete(self, node):
        # Find target node to physically remove
        if not node.left.is_real_node() or not node.right.is_real_node(): # Node is a leaf
            target = node
        else: # Node has two children, find its successor to replace it
            target = self._get_successor(node)

        # Child to reconnect
        child = target.left if target.left.is_real_node() else target.right

        if target.parent is None: # Target is the root
            self.root = child
        elif target == target.parent.left: # Target is a left child
            target.parent.left = child
        else: # Target is a right child
            target.parent.right = child

        # Reconnect the child to the parent of the target node
        if child.is_real_node():
            child.parent = target.parent

        # The node that we start rebalancing from is the parent of the target node, which is now the parent of the child that was reconnected. 
        rebalance_start_node = target.parent

        # Physically remove the target node
        if target != node: # Target is the successor of node
            target.parent = node.parent
            if node.parent is None: # Node is the root
                self.root = target
            elif node == node.parent.left: # Node is a left child
                node.parent.left = target
            else: # Node is a right child
                node.parent.right = target
        
            # Reconnect the left and right children of node to target
            target.left = node.left
            if target.left.is_real_node():
                target.left.parent = target
            target.right = node.right
            if target.right.is_real_node():
                target.right.parent = target

        # Update the height of the target node to be the same as the original node, since it is taking its place in the tree
        target.height = node.height

        # If the successor was an immediate child of the deleted node, rebalancing must start at the successor itself 
        if rebalance_start_node == node: 
            rebalance_start_node = target

        self._size -= 1

        if not self.is_avl:
            return
        
        # Cascade rebalance starting from the rebalance_start_node up to the root
        node = rebalance_start_node
        while node is not None:
            old_height = node.height
            new_height = 1 + max(node.left.height, node.right.height)
            balance_factor = node.left.height - node.right.height

            if abs(balance_factor) == 2: # Node is unbalanced, rebalance it
                _, _, new_root = self._rebalance(node)
                # After rebalancing, the new root of the subtree is the parent of the node that was rotated up, so we continue checking for balance and updating heights from there
                node = new_root.parent 
            else: # Node is balanced, just update its height if needed and continue up the tree
                if new_height != old_height:
                    node.height = new_height
                    node = node.parent # Continue up the tree to check if ancestors are unbalanced and update their heights
                else:
                    break # The height did not change => tree is valid up to the root

    """returns a list representing dictionary 

    @rtype: list
    @returns: a list of (key, value) tuples sorted by key, representing the data structure
    """

    def avl_to_list(self):
        # Iterative in-order traversal to avoid recursion depth issues in large trees
        result = []
        stack = [] # Stack to keep track of the nodes to visit
        node = self.root

        while stack or node.is_real_node():
            if node.is_real_node():
                stack.append(node)
                node = node.left
            else:
                node = stack.pop()
                result.append((node.key, node.value))
                node = node.right

        return result

    """returns the number of items in dictionary 

    @rtype: int
    @returns: the number of items in dictionary 
    """

    def size(self):
        return self._size

    """returns the root of the tree representing the dictionary

    @rtype: AVLNode
    @returns: the root, None if the dictionary is empty
    """

    def get_root(self):
        return self.root if self.root.is_real_node() else None

    """returns the height of the tree

        @rtype: int
        @returns: the height of the tree 
        """

    def get_height(self):
        # By definition avl trees always maintain the height of the tree
        if self.is_avl:
            return self.root.height
        
        # Iterative dfs to find the maximum height of the tree to avoid recursion depth issues in large trees
        if not self.root.is_real_node():
            return -1
        
        max_height = -1
        stack = [(self.root, 0)] # Stack to keep track of the nodes to visit and their corresponding heights

        while stack:
            node, height = stack.pop()
            if node.is_real_node():
                max_height = max(max_height, height)
            if node.right.is_real_node():
                stack.append((node.right, height + 1))
            if node.left.is_real_node():
                stack.append((node.left, height + 1))
                
        return max_height
    
    # ===Helper methods===

    """returns the successor of a node in the in-order traversal of the tree
    @type node: AVLNode
    @param node: the node whose successor is to be found
    @rtype: AVLNode
    @returns: the successor of node in the in-order traversal of the tree, or None if node is the maximum element
    @pre: node is a real pointer to a node in self
    """
    def _get_successor(self, node):
        # If the node has a right child, the successor is the leftmost node in the right subtree
        if node.right.is_real_node():
            successor = node.right
            while successor.left.is_real_node():
                successor = successor.left
            return successor
        
        # If the node does not have a right child, the successor is the lowest ancestor of node whose left child is also an ancestor of node
        successor = node.parent
        while successor is not None and node == successor.right:
            node = successor
            successor = successor.parent
        return successor


    """ Performs a left rotation on the subtree rooted at node y and returns the new root of the subtree.
    @type y: AVLNode
    @param y: the node around which the left rotation is performed
    @rtype: int
    @returns: the height change of the subtree after rotation
    @pre: y is a real node and has a right child that is a real node
    """
    def _rotate_left(self, y):
        # =Rotating=
        x = y.right
        T2 = x.left # T2 will become the right child of y after rotation

        x.parent = y.parent
        if y.parent is None: # y is the root
            self.root = x # x is the new root
        elif y == y.parent.left: # y is a left child 
            y.parent.left = x #x is the new left child
        else: # y is a right child
            y.parent.right = x # x is the new right child

        x.left = y 
        y.parent = x 

        y.right = T2
        if T2.is_real_node():
            T2.parent = y
        
        # =Updating heights=
        height_change = 0
        y_new_height = 1 + max(y.left.height, y.right.height)
        if y_new_height != y.height:
            height_change += 1
            y.height = y_new_height
        x_new_height = 1 + max(x.left.height, x.right.height)
        if x_new_height != x.height:
            height_change += 1
            x.height = x_new_height

        return height_change

    """ Performs a right rotation on the subtree rooted at node x and returns the new root of the subtree.
    @type x: AVLNode
    @param x: the node around which the right rotation is performed
    @rtype: int
    @returns: the height change of the subtree after rotation
    @pre: x is a real node and has a left child that is a real node
    """
    def _rotate_right(self, x):
        # =Rotating=
        y = x.left
        T2 = y.right # T2 will become the left child of x after rotation

        y.parent = x.parent
        if x.parent is None: # x is the root
            self.root = y # y is the new root
        elif x == x.parent.left: # x is a left child 
            x.parent.left = y #y is the new left child
        else: # x is a right child
            x.parent.right = y # y is the new right child

        y.right = x 
        x.parent = y 

        x.left = T2
        if T2.is_real_node():
            T2.parent = x
        
        # =Updating heights=
        height_change = 0

        x_new_height = 1 + max(x.left.height, x.right.height)
        if x_new_height != x.height:
            height_change += 1
            x.height = x_new_height

        y_new_height = 1 + max(y.left.height, y.right.height)
        if y_new_height != y.height:
            height_change += 1
            y.height = y_new_height

        return height_change
    

    """Rebalances the subtree rooted at node if it is unbalanced and returns the new root of the subtree.
    @type node: AVLNode
    @param node: the root of the subtree to rebalance
    @rtype: tuple[int, int, AVLNode]
    @returns: a tuple containing the number of rotations performed, the total height changes, and the new root of the subtree
    @pre: node is a real node
    """
    def _rebalance(self, node):
        balance_factor = node.left.height - node.right.height
        rotations = 0
        height_changes = 0
        new_root = node

        if balance_factor == 2: # Left heavy
            left_balance_factor = node.left.left.height - node.left.right.height
            if left_balance_factor == -1: # Left-Right case: first rotate left on the left child, then rotate right on the node
                height_change = self._rotate_left(node.left)
                height_changes += height_change
                rotations += 1
            # Left-Left case: rotate right on the node
            height_change = self._rotate_right(node)
            height_changes += height_change
            rotations += 1
            # After rotation, the new root of the subtree is the node that was rotated up (the child that was rotated up), which is now the parent of the original node
            new_root = node.parent

        elif balance_factor == -2: # Right heavy
            right_balance_factor = node.right.left.height - node.right.right.height
            if right_balance_factor == 1: # Right-Left case: first rotate right on the right child, then rotate left on the node
                height_change = self._rotate_right(node.right)
                height_changes += height_change
                rotations += 1
            # Right-Right case: rotate left on the node
            height_change = self._rotate_left(node)
            height_changes += height_change
            rotations += 1
            # After rotation, the new root of the subtree is the node that was rotated up (the child that was rotated up), which is now the parent of the original node
            new_root = node.parent

        return rotations, height_changes, new_root

