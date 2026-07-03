"""
Boyer-Moore Pattern Matching Algorithm

This module implements the Boyer-Moore algorithm which searches from
right to left and uses two heuristics for efficiency.

Time Complexity: O(n/m) best case, O(n*m) worst case
Space Complexity: O(k) where k is alphabet size
"""

def build_bad_character_table(pattern):
    """
    Builds the bad character shift table for Boyer-Moore algorithm.
    
    Args:
        pattern (str): The pattern for which to build the table
        
    Returns:
        dict: Bad character table
    """
    bad_char = {}
    m = len(pattern)
    
    for i in range(m):
        bad_char[pattern[i]] = m - i - 1
    
    return bad_char


def build_good_suffix_table(pattern):
    """
    Builds the good suffix shift table for Boyer-Moore algorithm.
    
    Args:
        pattern (str): The pattern for which to build the table
        
    Returns:
        list: Good suffix table
    """
    m = len(pattern)
    good_suffix = [m] * (m + 1)
    f = [0] * (m + 1)
    s = [0] * (m + 1)
    f[m] = m + 1
    j = m + 1
    
    for i in range(m, 0, -1):
        while j <= m and pattern[i - 1] != pattern[j - 1]:
            if good_suffix[j] == j:
                good_suffix[j] = j - i
            j = f[j]
        
        f[i - 1] = j - 1
        j -= 1
    
    j = f[0]
    for i in range(m):
        if good_suffix[i] == m:
            good_suffix[i] = j
        if i == j:
            j = f[j]
    
    return good_suffix


def search(text, pattern, case_insensitive=False):
    """
    Searches for all occurrences of pattern in text using Boyer-Moore algorithm.
    
    Args:
        text (str): The text to search in
        pattern (str): The pattern to search for
        case_insensitive (bool): Whether to perform case-insensitive search
        
    Returns:
        list: Indices where pattern is found in text
    """
    if not text or not pattern:
        return []
    
    if case_insensitive:
        text = text.lower()
        pattern = pattern.lower()
    
    n = len(text)
    m = len(pattern)
    
    if m > n:
        return []
    
    bad_char = build_bad_character_table(pattern)
    good_suffix = build_good_suffix_table(pattern)
    matches = []
    
    i = 0
    while i <= n - m:
        j = m - 1
        
        # Compare pattern with text from right to left
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        
        if j < 0:
            # Pattern found
            matches.append(i)
            i += good_suffix[0]
        else:
            # Calculate shift amount
            bad_char_shift = bad_char.get(text[i + j], m)
            good_suffix_shift = good_suffix[j + 1]
            
            # Take the maximum of the two shifts
            i += max(bad_char_shift, good_suffix_shift)
    
    return matches


def get_algorithm_info():
    """Returns information about the algorithm."""
    return {
        "name": "Boyer-Moore",
        "time_complexity": "O(n/m) best, O(n*m) worst",
        "space_complexity": "O(k) alphabet size",
        "description": "Right-to-left comparison with character heuristics.",
        "best_for": "Large texts with small patterns",
        "worst_for": "Very small pattern lengths"
    }
