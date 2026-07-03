"""
Timer Utility Module

This module provides timing functionality for measuring algorithm execution time.
"""

import time
from contextlib import contextmanager


class Timer:
    """Context manager for measuring execution time."""
    
    def __init__(self, name="Operation"):
        """
        Initialize the timer.
        
        Args:
            name (str): Name of the operation being timed
        """
        self.name = name
        self.start_time = None
        self.end_time = None
        self.elapsed = 0.0
    
    def __enter__(self):
        """Start timing."""
        self.start_time = time.perf_counter()
        return self
    
    def __exit__(self, *args):
        """Stop timing."""
        self.end_time = time.perf_counter()
        self.elapsed = self.end_time - self.start_time
    
    def __str__(self):
        """Return formatted time string."""
        return f"{self.name}: {self.elapsed:.6f} seconds"
    
    def get_elapsed(self):
        """
        Get elapsed time.
        
        Returns:
            float: Elapsed time in seconds
        """
        return self.elapsed


def measure_time(func, *args, **kwargs):
    """
    Measures execution time of a function.
    
    Args:
        func: Function to measure
        *args: Positional arguments for function
        **kwargs: Keyword arguments for function
        
    Returns:
        tuple: (result, execution_time)
    """
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    
    return result, end - start


def format_time(seconds):
    """
    Formats time in seconds to readable format.
    
    Args:
        seconds (float): Time in seconds
        
    Returns:
        str: Formatted time string
    """
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.2f} μs"
    elif seconds < 1:
        return f"{seconds * 1000:.2f} ms"
    else:
        return f"{seconds:.2f} s"


class PerformanceComparison:
    """Class for comparing performance of multiple operations."""
    
    def __init__(self):
        """Initialize the comparison tracker."""
        self.results = {}
    
    def add_result(self, name, execution_time):
        """
        Add a measurement result.
        
        Args:
            name (str): Name of the operation
            execution_time (float): Execution time in seconds
        """
        self.results[name] = execution_time
    
    def get_fastest(self):
        """
        Get the fastest operation.
        
        Returns:
            tuple: (name, time)
        """
        if not self.results:
            return None, None
        
        fastest_name = min(self.results, key=self.results.get)
        return fastest_name, self.results[fastest_name]
    
    def get_slowest(self):
        """
        Get the slowest operation.
        
        Returns:
            tuple: (name, time)
        """
        if not self.results:
            return None, None
        
        slowest_name = max(self.results, key=self.results.get)
        return slowest_name, self.results[slowest_name]
    
    def get_summary(self):
        """
        Get performance summary.
        
        Returns:
            dict: Summary statistics
        """
        if not self.results:
            return {}
        
        times = list(self.results.values())
        return {
            "fastest": min(times),
            "slowest": max(times),
            "average": sum(times) / len(times),
            "total": sum(times)
        }
    
    def get_sorted_results(self, reverse=False):
        """
        Get results sorted by execution time.
        
        Args:
            reverse (bool): Sort in descending order if True
            
        Returns:
            list: Sorted list of (name, time) tuples
        """
        return sorted(self.results.items(), key=lambda x: x[1], reverse=reverse)
