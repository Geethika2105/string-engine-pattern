"""
Knuth-Morris-Pratt (KMP) Pattern Matching Algorithm

This module implements the KMP algorithm which uses a pre-computed
Longest Proper Prefix (LPP) array to avoid unnecessary comparisons.

Time Complexity: O(n + m)
Space Complexity: O(m)
"""

def compute_lps(pattern):
    """
    Computes the Longest Proper Prefix which is also Suffix (LPS) array.
    
    Args:
        pattern (str): The pattern for which to compute LPS
        
    Returns:
        list: LPS array
    """
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    
    return lps


def search(text, pattern, case_insensitive=False):
    """
    Searches for all occurrences of pattern in text using KMP algorithm.
    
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
    
    lps = compute_lps(pattern)
    matches = []
    i = 0  # index for text
    j = 0  # index for pattern
    
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        
        if j == m:
            matches.append(i - j)
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return matches


def get_algorithm_info():
    """Returns information about the algorithm."""
    return {
        "name": "KMP (Knuth-Morris-Pratt)",
        "time_complexity": "O(n + m)",
        "space_complexity": "O(m)",
        "description": "Uses LPS array to skip redundant comparisons.",
        "best_for": "Medium-sized patterns and texts",
        "worst_for": "Very large pattern preprocessing overhead"
    }
