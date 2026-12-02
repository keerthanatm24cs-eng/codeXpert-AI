import re


def analyze_code(language, code):

    if not code.strip():
        return {
            "success": False,
            "error": "Please enter some code to analyze."
        }

    lines = code.splitlines()
    clean_lines = [
        line for line in lines
        if line.strip() and not line.strip().startswith("#")
    ]

    # --------------------------------------------------
    # BASIC LOOP DETECTION
    # --------------------------------------------------

    loop_indents = []
    loop_count = 0
    max_nested_depth = 0

    for line in lines:
        stripped = line.strip()

        if not stripped or stripped.startswith("#"):
            continue

        indent = len(line) - len(line.lstrip())

        while loop_indents and indent <= loop_indents[-1]:
            loop_indents.pop()

        if re.match(r"^(for|while)\b", stripped):
            loop_count += 1
            loop_indents.append(indent)
            max_nested_depth = max(
                max_nested_depth,
                len(loop_indents)
            )

    sorting = bool(re.search(
        r"\bsorted\s*\(|\.\s*sort\s*\(",
        code
    ))

    logarithmic_loop = bool(
        re.search(r"\bwhile\b", code)
        and re.search(
            r"\w+\s*//=\s*2|"
            r"\w+\s*=\s*\w+\s*//\s*2|"
            r"\w+\s*=\s*\w+\s*/\s*2",
            code
        )
    )

    binary_search = bool(
        re.search(r"\bwhile\b", code)
        and re.search(r"\bmid\b", code)
        and re.search(r"\b(?:low|left|start)\s*=", code)
        and re.search(r"\b(?:high|right|end)\s*=", code)
    )

    # --------------------------------------------------
    # SORTING ALGORITHMS
    # --------------------------------------------------

    optimized_bubble_sort = bool(
        re.search(r"\bswapped\b", code)
        and re.search(r"\bbreak\b", code)
        and loop_count >= 2
    )

    insertion_sort_pattern = bool(
        re.search(r"\bkey\s*=", code)
        and re.search(r"\bwhile\b", code)
        and re.search(r"\bj\s*[-+]=\s*1", code)
    )

    selection_sort_pattern = bool(
        re.search(r"\bmin_index\b|\bmin_idx\b", code)
        and re.search(r"\bfor\b", code)
    )

    merge_sort_pattern = bool(
        re.search(r"\bmerge_sort\s*\(", code)
        and re.search(r"\bmerge\s*\(", code)
        and re.search(r"\bmid\b", code)
    )

    quick_sort_pattern = bool(
        re.search(r"\bpivot\s*=", code)
        and re.search(r"\bquick_sort\s*\(", code)
    )

    heap_sort_pattern = bool(
        re.search(r"\bheap_sort\s*\(", code)
        and re.search(r"\bheapify\s*\(", code)
    )

    counting_sort_pattern = bool(
        re.search(r"\bcounting_sort\s*\(", code)
        and re.search(r"\bcount\s*=", code)
        and re.search(r"\bmax\s*\(", code)
    )

    radix_sort_pattern = bool(
        re.search(r"\bradix_sort\s*\(", code)
        and re.search(r"\bexp\s*\*=\s*10", code)
    )

    bucket_sort_pattern = bool(
        re.search(r"\bbucket_sort\s*\(", code)
        and re.search(r"\bbuckets\s*=", code)
        and re.search(r"\bbucket\.sort\s*\(", code)
    )

    shell_sort_pattern = bool(
        re.search(r"\bshell_sort\s*\(", code)
        and re.search(r"\bgap\s*//=\s*2", code)
    )

    tim_sort_pattern = bool(
        re.search(r"\bsorted\s*\(", code)
        or re.search(r"\.sort\s*\(", code)
    )

    # --------------------------------------------------
    # MATRIX ALGORITHMS
    # --------------------------------------------------

    matrix_multiplication_pattern = bool(
        re.search(r"\bmatrix_multiply\s*\(", code)
        and re.search(r"\brows_A\s*=", code)
        and re.search(r"\bcols_B\s*=", code)
        and loop_count >= 3
    )

    matrix_transpose_pattern = bool(
        re.search(r"\btranspose_matrix\s*\(", code)
        and re.search(r"\bresult\s*\[\s*j\s*\]\s*\[\s*i\s*\]\s*=", code)
    )

    matrix_addition_pattern = bool(
        re.search(r"\bmatrix_addition\s*\(", code)
        and re.search(r"\bresult\s*\[\s*i\s*\]\s*\[\s*j\s*\]\s*=", code)
        and re.search(r"\bA\s*\[\s*i\s*\]\s*\[\s*j\s*\]", code)
        and re.search(r"\bB\s*\[\s*i\s*\]\s*\[\s*j\s*\]", code)
    )

    spiral_matrix_pattern = bool(
        re.search(r"\bspiral_order\s*\(", code)
        and re.search(r"\bresult\s*=\s*\[\s*\]", code)
        and re.search(r"\bmatrix\.pop\s*\(\s*0\s*\)", code)
    )

    # --------------------------------------------------
    # TREE ALGORITHMS
    # --------------------------------------------------

    inorder_traversal_pattern = bool(
        re.search(r"\bdef\s+inorder\s*\(", code)
        and re.search(r"\binorder\s*\(\s*root\.left\s*\)", code)
        and re.search(r"\binorder\s*\(\s*root\.right\s*\)", code)
    )

    preorder_traversal_pattern = bool(
        re.search(r"\bdef\s+preorder\s*\(", code)
        and re.search(r"\bpreorder\s*\(\s*root\.left\s*\)", code)
        and re.search(r"\bpreorder\s*\(\s*root\.right\s*\)", code)
    )

    postorder_traversal_pattern = bool(
        re.search(r"\bdef\s+postorder\s*\(", code)
        and re.search(r"\bpostorder\s*\(\s*root\.left\s*\)", code)
        and re.search(r"\bpostorder\s*\(\s*root\.right\s*\)", code)
    )

    count_leaf_nodes_pattern = bool(
        re.search(r"\bdef\s+count_leaves\s*\(", code)
        and re.search(r"\bcount_leaves\s*\(\s*root\.left\s*\)", code)
        and re.search(r"\bcount_leaves\s*\(\s*root\.right\s*\)", code)
    )

    bst_search_pattern = bool(
        re.search(r"\bdef\s+search_bst\s*\(", code)
        and re.search(r"\broot\.value\s*==\s*target", code)
        and re.search(r"\bsearch_bst\s*\(", code)
    )

    bst_min_pattern = bool(
        re.search(r"\bdef\s+find_min\s*\(", code)
        and re.search(r"\bwhile\s+root\.left\s*:", code)
        and re.search(r"\broot\s*=\s*root\.left", code)
    )

    bst_max_pattern = bool(
        re.search(r"\bdef\s+find_max\s*\(", code)
        and re.search(r"\bwhile\s+root\.right\s*:", code)
        and re.search(r"\broot\s*=\s*root\.right", code)
    )

    balanced_tree_pattern = bool(
        re.search(r"\bdef\s+is_balanced\s*\(", code)
        and re.search(r"\bdef\s+height\s*\(", code)
        and re.search(r"\babs\s*\(", code)
        and re.search(r"\bis_balanced\s*\(", code)
    )

    validate_bst_pattern = bool(
        re.search(r"\bdef\s+is_valid_bst\s*\(", code)
        and re.search(r"\bfloat\s*\(", code)
        and re.search(r"\broot\.left\b", code)
        and re.search(r"\broot\.right\b", code)
    )

    invert_tree_pattern = bool(
        re.search(r"\bdef\s+(?:invert_tree|mirror_tree)\s*\(", code)
        and re.search(
            r"root\.left\s*,\s*root\.right\s*="
            r"\s*root\.right\s*,\s*root\.left",
            code
        )
    )

    diameter_tree_pattern = bool(
        re.search(
            r"\bdef\s+(?:diameter|diameter_of_binary_tree)\s*\(",
            code
        )
        and re.search(r"\bheight\s*\(", code)
    )

    lca_bst_pattern = bool(
        re.search(r"\bdef\s+lowest_common_ancestor\s*\(", code)
        and re.search(r"\bp\.(?:val|value)\b", code)
        and re.search(r"\bq\.(?:val|value)\b", code)
    )

    identical_tree_pattern = bool(
        re.search(r"\bdef\s+(?:identical_trees|is_same_tree)\s*\(", code)
        and re.search(r"\.left\b", code)
        and re.search(r"\.right\b", code)
    )

    # --------------------------------------------------
    # GRAPH ALGORITHMS
    # --------------------------------------------------

    graph_dfs_pattern = bool(
        re.search(r"\bdef\s+dfs\s*\(", code)
        and re.search(r"\bvisited\.add\s*\(", code)
        and re.search(r"\bdfs\s*\(", code)
        and re.search(r"\bgraph\s*\[", code)
    )

    graph_bfs_pattern = bool(
    re.search(r"\bdef\s+(?:bfs|graph_bfs)\s*\(", code)
    and re.search(r"\bdeque\s*\(", code)
    and re.search(r"\bpopleft\s*\(", code)
    and re.search(r"\bvisited\.add\s*\(", code)
)
    graph_cycle_pattern = bool(
        re.search(r"\bdef\s+has_cycle\s*\(", code)
        and re.search(r"\bvisited\.add\s*\(", code)
        and re.search(r"\bparent\b", code)
        and re.search(r"\b(?:neighbor|neighbour)\s*!=\s*parent", code)
    )

    topological_sort_pattern = bool(
        re.search(r"\bdef\s+topological_sort\s*\(", code)
        and re.search(r"\bvisited\.add\s*\(", code)
        and (
            re.search(r"\bstack\.append\s*\(", code)
            or re.search(r"\bresult\.append\s*\(", code)
        )
    )

    dijkstra_pattern = bool(
        re.search(r"\bdef\s+dijkstra\s*\(", code)
        and re.search(r"\bheappop\s*\(", code)
        and re.search(r"\bheappush\s*\(", code)
        and re.search(r"\bdistances\s*=", code)
    )

    # --------------------------------------------------
    # ARRAY ALGORITHMS
    # --------------------------------------------------

    two_sum_pattern = bool(
        re.search(r"\bdef\s+two_sum\s*\(", code)
        and re.search(r"\bseen\s*=\s*\{\s*\}", code)
        and re.search(r"\btarget\s*-", code)
        and re.search(r"\bin\s+seen", code)
    )

    kadane_pattern = bool(
        re.search(r"\bdef\s+max_subarray\s*\(", code)
        and re.search(r"\bcurrent\s*=", code)
        and re.search(r"\bmaximum\s*=", code)
        and re.search(r"\bmax\s*\(", code)
    )

    prefix_sum_pattern = bool(
        re.search(r"\bdef\s+prefix_sum\s*\(", code)
        and re.search(r"\btotal\s*\+=\s*", code)
        and re.search(r"\bresult\.append\s*\(", code)
    )

    sliding_window_pattern = bool(
        re.search(r"\bdef\s+max_sum_subarray\s*\(", code)
        and re.search(r"\bwindow_sum\s*=", code)
        and re.search(r"\bwindow_sum\s*\+=", code)
        and re.search(r"\bwindow_sum\s*-=", code)
    )

    two_pointer_pattern = bool(
        re.search(r"\bdef\s+has_pair\s*\(", code)
        and re.search(r"\bleft\s*=\s*0", code)
        and re.search(r"\bright\s*=", code)
        and re.search(r"\bwhile\s+left\s*<\s*right", code)
    )

    merge_intervals_pattern = bool(
        re.search(r"\bdef\s+merge_intervals\s*\(", code)
        and re.search(r"\bintervals\.sort\s*\(", code)
        and re.search(r"\bmerged\.append\s*\(", code)
    )

    rotate_array_pattern = bool(
        re.search(r"\bdef\s+rotate_array\s*\(", code)
        and re.search(r"\bk\b", code)
        and (
            re.search(r"\breverse\s*\(", code)
            or re.search(r"\bnums\.reverse\s*\(", code)
            or re.search(r"\[\s*-\s*k\s*:", code)
        )
    )

    nested_pairs_pattern = bool(
        re.search(r"\bdef\s+find_pairs\s*\(", code)
        and re.search(r"\bpairs\s*=\s*\[\s*\]", code)
        and re.search(r"\bpairs\.append\s*\(", code)
        and re.search(r"\breturn\s+pairs\b", code)
    )

    # --------------------------------------------------
    # STRING ALGORITHMS
    # --------------------------------------------------

    palindrome_pattern = bool(
        re.search(r"\bdef\s+is_palindrome\s*\(", code)
        and re.search(r"s\s*==\s*s\s*\[\s*::\s*-1\s*\]", code)
    )

    anagram_pattern = bool(
        re.search(r"\bdef\s+is_anagram\s*\(", code)
        and re.search(r"\bsorted\s*\(\s*s1\s*\)", code)
        and re.search(r"\bsorted\s*\(\s*s2\s*\)", code)
    )

    naive_string_match_pattern = bool(
        re.search(
            r"\bdef\s+(?:naive_string_match|string_match)\s*\(",
            code
        )
        and re.search(r"\btext\b", code)
        and re.search(r"\bpattern\b", code)
        and re.search(r"\bappend\s*\(", code)
    )

    kmp_pattern = bool(
        re.search(r"\bdef\s+kmp_search\s*\(", code)
        and re.search(r"\blps\b", code)
        and re.search(r"\bpositions\.append\s*\(", code)
    )

    # --------------------------------------------------
    # RECURSION DETECTION
    # --------------------------------------------------

    function_matches = list(re.finditer(
        r"\bdef\s+(\w+)\s*\([^)]*\)\s*:",
        code
    ))

    recursive_functions = []

    for index, match in enumerate(function_matches):
        function_name = match.group(1)

        start = match.end()
        end = (
            function_matches[index + 1].start()
            if index + 1 < len(function_matches)
            else len(code)
        )

        body = code[start:end]

        calls = re.findall(
            rf"\b{re.escape(function_name)}\s*\(",
            body
        )

        if calls:
            recursive_functions.append({
                "name": function_name,
                "calls": len(calls),
                "body": body
            })

    recursive = bool(recursive_functions)

    recursive_binary_search = any(
        item["calls"] >= 1
        and re.search(r"\bmid\b", item["body"])
        and re.search(r"\b(?:low|start)\b", item["body"])
        and re.search(r"\b(?:high|end)\b", item["body"])
        for item in recursive_functions
    )

    exponential_recursion = any(
        item["calls"] >= 2
        for item in recursive_functions
    )

    divide_conquer_recursion = any(
        item["calls"] >= 2
        and re.search(r"\bmid\b", item["body"])
        for item in recursive_functions
    )

    # --------------------------------------------------
    # COMPREHENSIONS AND STRING OPERATIONS
    # --------------------------------------------------

    nested_list_comprehension = bool(re.search(
        r"\[[^\]]*\bfor\b[^\]]*\bfor\b[^\]]*\]",
        code
    ))

    nested_dictionary_comprehension = bool(re.search(
        r"\{[^{}]*\{[^{}]*\bfor\b[^{}]*\}[^{}]*\bfor\b[^{}]*\}",
        code
    ))

    nested_set_comprehension = bool(re.search(
        r"\{[^{}]*\bfor\b[^{}]*\bfor\b[^{}]*\}",
        code
    ))

    list_comprehension = bool(re.search(
        r"\[[^\]]*\bfor\s+\w+\s+in\b[^\]]*\]",
        code
    ))

    dictionary_comprehension = bool(re.search(
        r"\{[^{}]*:\s*[^{}]*\bfor\s+\w+\s+in\b[^{}]*\}",
        code
    ))

    set_comprehension = bool(re.search(
        r"\{(?![^{}]*:)[^{}]*\bfor\s+\w+\s+in\b[^{}]*\}",
        code
    ))

    generator_expression = bool(re.search(
        r"\([^()]*\bfor\s+\w+\s+in\b[^()]*\)",
        code
    ))

    string_slicing = bool(re.search(
        r"\[\s*:\s*:\s*-?1\s*\]",
        code
    ))

    string_concatenation = bool(
        loop_count > 0
        and re.search(r"\w+\s*\+=", code)
        and re.search(r"""["']""", code)
    )

    list_membership_comprehension = bool(re.search(
        r"\[[^\]]*\bfor\b[^\]]*\bif\b[^\]]*\bin\b[^\]]*\]",
        code
    ))

    # --------------------------------------------------
    # BEST AND WORST CASE DETECTION
    # --------------------------------------------------

    linear_search_pattern = bool(
        re.search(r"\bfor\s+\w+\s+in\b", code)
        and re.search(r"\bif\b[^\n]*==", code)
        and re.search(r"\breturn\b", code)
    )

    short_circuit_iteration = bool(re.search(
        r"\b(?:any|all)\s*\(",
        code
    ))

    # --------------------------------------------------
    # TIME COMPLEXITY
    # --------------------------------------------------

    if matrix_multiplication_pattern:
        time_complexity = "O(n³)"

    elif balanced_tree_pattern or diameter_tree_pattern:
        time_complexity = "O(n²) - worst case"

    elif graph_cycle_pattern or topological_sort_pattern:
        time_complexity = "O(V + E)"

    elif graph_dfs_pattern or graph_bfs_pattern:
        time_complexity = "O(V + E)"

    elif dijkstra_pattern:
        time_complexity = "O((V + E) log V)"

    elif two_sum_pattern or kadane_pattern or prefix_sum_pattern:
        time_complexity = "O(n)"

    elif sliding_window_pattern or two_pointer_pattern:
        time_complexity = "O(n)"

    elif merge_intervals_pattern:
        time_complexity = "O(n log n)"

    elif rotate_array_pattern:
        time_complexity = "O(n)"

    elif palindrome_pattern:
        time_complexity = "O(n)"

    elif anagram_pattern:
        time_complexity = "O(n log n)"

    elif naive_string_match_pattern:
        time_complexity = "O(n × m) - worst case"

    elif kmp_pattern:
        time_complexity = "O(n + m)"

    elif merge_sort_pattern:
        time_complexity = "O(n log n)"

    elif heap_sort_pattern:
        time_complexity = "O(n log n)"

    elif quick_sort_pattern:
        time_complexity = "O(n log n) - average"

    elif counting_sort_pattern:
        time_complexity = "O(n + k)"

    elif radix_sort_pattern:
        time_complexity = "O(d × n)"

    elif bucket_sort_pattern:
        time_complexity = "O(n) - average"

    elif shell_sort_pattern:
        time_complexity = "O(n log n) - estimated"

    elif tim_sort_pattern:
        time_complexity = "O(n log n)"

    elif insertion_sort_pattern or selection_sort_pattern:
        time_complexity = "O(n²)"

    elif inorder_traversal_pattern or preorder_traversal_pattern:
        time_complexity = "O(n)"

    elif postorder_traversal_pattern or count_leaf_nodes_pattern:
        time_complexity = "O(n)"

    elif invert_tree_pattern or validate_bst_pattern:
        time_complexity = "O(n)"

    elif identical_tree_pattern:
        time_complexity = "O(n)"

    elif lca_bst_pattern:
        time_complexity = "O(log n) - average"

    elif bst_search_pattern or bst_min_pattern or bst_max_pattern:
        time_complexity = "O(log n) - average"

    elif spiral_matrix_pattern:
        time_complexity = "O(n²)"

    elif matrix_addition_pattern or matrix_transpose_pattern:
        time_complexity = "O(n × m)"

    elif list_membership_comprehension:
        time_complexity = "O(n × m)"

    elif nested_pairs_pattern:
        time_complexity = "O(n²)"

    elif max_nested_depth >= 3:
        time_complexity = "O(n³)"

    elif max_nested_depth == 2:
        time_complexity = "O(n²)"

    elif exponential_recursion:
        time_complexity = "O(2^n) - estimated"

    elif recursive_binary_search or binary_search or logarithmic_loop:
        time_complexity = "O(log n) - estimated"

    elif divide_conquer_recursion:
        time_complexity = "O(n log n) - estimated"

    elif recursive:
        time_complexity = "O(n) - estimated"

    elif nested_list_comprehension or nested_dictionary_comprehension or nested_set_comprehension:
        time_complexity = "O(n²)"

    elif string_concatenation:
        time_complexity = "O(n²) - estimated"

    elif list_comprehension or dictionary_comprehension or set_comprehension:
        time_complexity = "O(n)"

    elif generator_expression:
        time_complexity = "O(n)"

    elif string_slicing:
        time_complexity = "O(n)"

    elif loop_count > 0:
        time_complexity = "O(n)"

    else:
        time_complexity = "O(1)"

    # --------------------------------------------------
    # BEST CASE AND WORST CASE
    # --------------------------------------------------

    best_case_time_complexity = time_complexity
    worst_case_time_complexity = time_complexity
    if merge_sort_pattern:
      best_case_time_complexity = "O(n log n)"
      worst_case_time_complexity = "O(n log n)"
    elif naive_string_match_pattern:
      best_case_time_complexity = "O(n)"
      worst_case_time_complexity = "O(n × m)"

    elif two_sum_pattern:
      best_case_time_complexity = "O(1)"
      worst_case_time_complexity = "O(n)"

    elif linear_search_pattern:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"

    elif binary_search or recursive_binary_search:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(log n)"

    elif balanced_tree_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n²)"

    elif diameter_tree_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n²)"

    elif validate_bst_pattern:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"

    elif invert_tree_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n)"

    elif identical_tree_pattern:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"

    elif lca_bst_pattern:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"

    elif bst_search_pattern or bst_min_pattern or bst_max_pattern:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"


    elif merge_intervals_pattern:
        best_case_time_complexity = "O(n log n)"
        worst_case_time_complexity = "O(n log n)"

    elif rotate_array_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n)"

    elif kadane_pattern or prefix_sum_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n)"

    elif sliding_window_pattern:
      best_case_time_complexity = "O(n)"
      worst_case_time_complexity = "O(n)"

    elif two_pointer_pattern:
      best_case_time_complexity = "O(1)"
      worst_case_time_complexity = "O(n)"

    elif graph_dfs_pattern or graph_bfs_pattern or graph_cycle_pattern:
        best_case_time_complexity = "O(V + E)"
        worst_case_time_complexity = "O(V + E)"

    elif topological_sort_pattern:
        best_case_time_complexity = "O(V + E)"
        worst_case_time_complexity = "O(V + E)"

    elif dijkstra_pattern:
        best_case_time_complexity = "O((V + E) log V)"
        worst_case_time_complexity = "O((V + E) log V)"

    elif optimized_bubble_sort:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n²)"

    elif insertion_sort_pattern:
        best_case_time_complexity = "O(n)"
        worst_case_time_complexity = "O(n²)"

    elif selection_sort_pattern:
        best_case_time_complexity = "O(n²)"
        worst_case_time_complexity = "O(n²)"

    elif quick_sort_pattern:
        best_case_time_complexity = "O(n log n)"
        worst_case_time_complexity = "O(n²)"

    elif short_circuit_iteration:
        best_case_time_complexity = "O(1)"
        worst_case_time_complexity = "O(n)"

    # --------------------------------------------------
    # SPACE COMPLEXITY
    # --------------------------------------------------

    set_creation = bool(re.search(
        r"\b\w+\s*=\s*set\s*\(",
        code
    ))

    list_creation = bool(re.search(
        r"\b\w+\s*=\s*\[\s*\]|\.append\s*\(",
        code
    ))

    dictionary_creation = bool(re.search(
        r"\b\w+\s*=\s*\{\s*\}",
        code
    ))

    matrix_creation = bool(
        re.search(r"\bmatrix\s*=\s*\[\s*\]", code)
        or re.search(r"\bresult\s*=\s*\[\s*\]\s*\n", code)
    )
    if merge_sort_pattern:
      space_complexity = "O(n)"

    elif merge_intervals_pattern:
      space_complexity = "O(n)"

    elif matrix_multiplication_pattern:
        space_complexity = "O(n²)"

    elif matrix_addition_pattern or matrix_transpose_pattern:
        space_complexity = "O(n × m)"

    elif spiral_matrix_pattern:
        space_complexity = "O(n²)"

    elif graph_dfs_pattern or graph_cycle_pattern:
        space_complexity = "O(V)"

    elif graph_bfs_pattern or topological_sort_pattern:
        space_complexity = "O(V)"

    elif dijkstra_pattern:
        space_complexity = "O(V)"

    elif two_sum_pattern:
        space_complexity = "O(n)"

    elif kadane_pattern or two_pointer_pattern:
        space_complexity = "O(1)"

    elif prefix_sum_pattern:
        space_complexity = "O(n)"

    elif sliding_window_pattern:
        space_complexity = "O(1)"

    elif rotate_array_pattern:
        if re.search(r"\bnums\.reverse\s*\(", code):
            space_complexity = "O(1)"
        elif re.search(r"\breverse\s*\(", code):
            space_complexity = "O(1)"
        else:
            space_complexity = "O(n)"

    elif palindrome_pattern:
        space_complexity = "O(n)"

    elif anagram_pattern:
        space_complexity = "O(n)"

    elif naive_string_match_pattern:
        space_complexity = "O(n)"

    elif kmp_pattern:
        space_complexity = "O(m)"

    elif nested_pairs_pattern:
        space_complexity = "O(n²)"

    elif heap_sort_pattern:
        space_complexity = "O(1) - estimated"

    elif quick_sort_pattern:
        space_complexity = "O(log n) - average"

    elif radix_sort_pattern:
        space_complexity = "O(n)"

    elif counting_sort_pattern:
        space_complexity = "O(n + k)"

    elif bucket_sort_pattern:
        space_complexity = "O(n)"

    elif balanced_tree_pattern or diameter_tree_pattern:
        space_complexity = "O(n)"

    elif validate_bst_pattern or invert_tree_pattern:
        space_complexity = "O(n)"

    elif lca_bst_pattern or identical_tree_pattern:
        space_complexity = "O(n)"

    elif (
        inorder_traversal_pattern
        or preorder_traversal_pattern
        or postorder_traversal_pattern
        or count_leaf_nodes_pattern
    ):
        space_complexity = "O(n)"

    elif bst_search_pattern:
        space_complexity = "O(log n) - average"

    elif bst_min_pattern or bst_max_pattern:
        space_complexity = "O(1)"

    elif recursive_binary_search:
        space_complexity = "O(log n) - estimated"

    elif (
        matrix_creation
        or nested_list_comprehension
        or nested_dictionary_comprehension
        or nested_set_comprehension
    ):
        space_complexity = "O(n²) - estimated"

    elif recursive or list_creation or set_creation or dictionary_creation:
        space_complexity = "O(n) - estimated"

    elif (
        list_comprehension
        or dictionary_comprehension
        or set_comprehension
        or string_slicing
        or string_concatenation
    ):
        space_complexity = "O(n) - estimated"

    else:
        space_complexity = "O(1) - estimated"

    # --------------------------------------------------
    # EFFICIENCY SCORE
    # --------------------------------------------------

    if time_complexity == "O(1)":
        efficiency = 95

    elif time_complexity in (
        "O(n)",
        "O(log n) - estimated"
    ):
        efficiency = 80

    elif "average" in time_complexity:
        efficiency = 70

    else:
        efficiency = 65

    # --------------------------------------------------
    # SUGGESTIONS
    # --------------------------------------------------

    suggestions = []

    if max_nested_depth >= 2:
        suggestions.append(
            "Review nested loops for possible optimization."
        )

    if sorting:
        suggestions.append(
            "Sorting operations generally take O(n log n) time."
        )

    if recursive:
        suggestions.append(
            "Check recursion depth and repeated calculations."
        )

    if logarithmic_loop or binary_search or recursive_binary_search:
        suggestions.append(
            "The code contains a logarithmic search or loop pattern."
        )

    if not suggestions:
        suggestions.append(
            "Review the code for opportunities to improve readability."
        )

    # --------------------------------------------------
    # FINAL RESULT
    # --------------------------------------------------

    return {
        "success": True,
        "language": language,
        "time_complexity": time_complexity,
        "best_case_time_complexity": best_case_time_complexity,
        "worst_case_time_complexity": worst_case_time_complexity,
        "space_complexity": space_complexity,
        "efficiency": efficiency,
        "lines_of_code": len(clean_lines),
        "code_quality": "Basic static analysis",
        "bottlenecks": suggestions,
        "suggestions": suggestions
    }