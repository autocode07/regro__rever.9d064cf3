"""Tools for dealing with activity DAGs."""


def find_path(dag, ends, done=frozenset(), path=None, already_done=None):
    """Returns a list that includes all end points for a given DAG.

    Parameters
    ----------
    dag : dict of names to activities
        A DAG of all possible activities
    ends : set of str
        End points to compute.
    done : set of str, optional
        The nodes that have already been computed
    path : list of str, optional
        This is the return value of which activities to execute in which order.
    already_done : list of str
        The return value  of the activities that have already been computed
        that would otherwise need to be computed.

    Returns
    -------
    path : list of str
        The path through the DAG.
    already_done : list of str
        Activities that have already been computed that would otherwise need to
        be computed.
    """
    if path is None:
        path = []
    if already_done is None:
        already_done = []
    
    # Keep track of what we've processed to avoid cycles and duplicates
    processed = set(path + already_done)
    
    # Process each end point
    for end in ends:
        if end not in processed:
            _traverse_dependencies(dag, end, done, path, already_done, processed)
    
    return path, already_done


def _traverse_dependencies(dag, node, done, path, already_done, processed):
    """Helper function to recursively traverse dependencies."""
    if node in processed:
        return
    
    # If this node is already done, add it to already_done list
    if node in done:
        already_done.append(node)
        processed.add(node)
        return
    
    # Get dependencies for this node
    dependencies = dag.get(node, [])
    
    # Process all dependencies first
    for dep in dependencies:
        if dep not in processed:
            _traverse_dependencies(dag, dep, done, path, already_done, processed)
    
    # Add current node to path after all dependencies are processed
    path.append(node)
    processed.add(node)
