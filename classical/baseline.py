from itertools import product

def max_cut(edges):
    nodes = sorted(set(
        node for edge in edges for node in edge[:2]
    ))

    best_cut = -1
    best_groups = None

    for assignment in product([0, 1], repeat=len(nodes)):
        groups = dict(zip(nodes, assignment))

        cut_value = sum(
            weight for u, v, weight in edges
            if groups[u] != groups[v]
        )

        if cut_value > best_cut:
            best_cut = cut_value
            best_groups = groups

    return best_cut, best_groups


if __name__ == "__main__":
    edges = [
        ("J1", "J2", 5),
        ("J1", "J3", 2),
        ("J2", "J4", 4),
        ("J3", "J4", 3),
    ]

    score, groups = max_cut(edges)

    print("Maximum cut:", score)
    print("Job assignments:", groups)
