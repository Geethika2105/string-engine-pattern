"""
Naive Pattern Matching Algorithm

This module implements the simplest string pattern matching algorithm.
It compares the pattern with every position in the text.

Time Complexity: O((n-m+1)*m) = O(n*m)
Space Complexity: O(1)
"""

def search(text, pattern, case_insensitive=False):
    """
    Searches for all occurrences of pattern in text using naive matching.
    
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
    
    matches = []
    text_len = len(text)
    pattern_len = len(pattern)
    
    # Search pattern at every position in text
    for i in range(text_len - pattern_len + 1):
        match = True
        for j in range(pattern_len):
            if text[i + j] != pattern[j]:
                match = False
                break
        
        if match:
            matches.append(i)
    
    return matches


def get_algorithm_info():
    """Returns information about the algorithm."""
    return {
        "name": "Naive Pattern Matching",
        "time_complexity": "O(n*m)",
        "space_complexity": "O(1)",
        "description": "Brute force approach that checks every position.",
        "best_for": "Educational purposes and small patterns",
        "worst_for": "Large texts with frequent pattern comparisons"
    }
