def alpha_beta(node, alpha, beta, maximizing):
    if isinstance(node, int):
        return node
    if maximizing:
        value = -float('inf')
        for child in node:
            value = max(value, alpha_beta(child, alpha,
                                          beta, False))
            alpha = max(alpha, value)
            if alpha >= beta: break
    else:
        value = float('inf')
        for child in node:
            value = min(value, alpha_beta(child, alpha,
                                          beta, True))
            beta = min(beta, value)
            if alpha >= beta: break
    return value

# Each inner list represents the children of a node.
tree = [[[10, 9], [14, 18]], [[3, 4], [5, 7]]]
print('Optimal value:', alpha_beta(tree, -float('inf'),
                                  float('inf'), True))
