def alpha_beta(node, alpha, beta, maximizing):
    if isinstance(node, int):
        return node
    if maximizing:
        value = float('-inf')
        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, value)
            if alpha >= beta:
                if node[i+1:]:
                    print('Pruned:', node[i+1:])
                break
        return value
    else:
        value = float('inf')
        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True))
            beta = min(beta, value)
            if alpha >= beta:
                if node[i+1:]:
                    print('Pruned:', node[i+1:])
                break
        return value

tree = [[[3,5],[6,9]], [[1,2],[0,-1]]]
result = alpha_beta(tree, float('-inf'), float('inf'), True)
print('Optimal value of MAX node:', result)
