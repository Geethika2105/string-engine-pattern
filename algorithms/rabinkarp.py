"""
Rabin-Karp Pattern Matching Algorithm

This module implements the Rabin-Karp algorithm which uses hashing
to find patterns. It's efficient for multiple pattern matching.

Time Complexity: O(n + m) average case, O(n*m) worst case
Space Complexity: O(1)
"""

# Prime number for hashing
PRIME = 101
BASE = 256


def compute_hash(string, length):
    """
    Computes hash value of a string.
    
    Args:
        string (str): The string to hash
        length (int): Length of substring to hash
        
    Returns:
        int: Hash value
    """
    hash_value = 0
    for i in range(length):
        hash_value = (hash_value * BASE + ord(string[i])) % PRIME
    return hash_value


def recalculate_hash(string, old_index, new_index, old_hash, pattern_len):
    """
    Recalculates hash value for next substring using rolling hash.
    
    Args:
        string (str): The text
        old_index (int): Starting index of old substring
        new_index (int): Starting index of new substring
        old_hash (int): Hash of old substring
        pattern_len (int): Length of pattern
        
    Returns:
        int: New hash value
    """
    new_hash = old_hash - ord(string[old_index]) * pow(BASE, pattern_len - 1, PRIME)
    new_hash = (new_hash * BASE + ord(string[new_index])) % PRIME
    
    if new_hash < 0:
        new_hash += PRIME
    
    return new_hash


def search(text, pattern, case_insensitive=False):
    """
    Searches for all occurrences of pattern in text using Rabin-Karp algorithm.
    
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
    
    matches = []
    pattern_hash = compute_hash(pattern, m)
    text_hash = compute_hash(text, m)
    
    # Slide the pattern over text one by one
    for i in range(n - m + 1):
        # Check if hashes match
        if pattern_hash == text_hash:
            # Verify by comparing actual strings (to handle hash collisions)
            if text[i:i + m] == pattern:
                matches.append(i)
        
        # Compute hash for next window of text
        if i < n - m:
            text_hash = recalculate_hash(text, i, i + m, text_hash, m)
    
    return matches


def get_algorithm_info():
    """Returns information about the algorithm."""
    return {
        "name": "Rabin-Karp",
        "time_complexity": "O(n + m) avg, O(n*m) worst",
        "space_complexity": "O(1)",
        "description": "Uses rolling hash for efficient pattern matching.",
        "best_for": "Multiple pattern search and plagiarism detection",
        "worst_for": "Single pattern search on small texts"
    }
