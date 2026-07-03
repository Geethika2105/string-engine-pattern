"""
Visualizer Utility Module

This module provides visualization functions for displaying search results and 
performance analysis using charts and formatting.
"""

import matplotlib.pyplot as plt
import matplotlib
from io import BytesIO
import base64


# Use non-interactive backend for better compatibility
matplotlib.use('Agg')


def highlight_matches_in_text(text, matches, pattern):
    """
    Creates a highlighted version of text with matches marked.
    
    Args:
        text (str): Original text
        matches (list): List of match indices
        pattern (str): The pattern that was matched
        
    Returns:
        str: Text with match information
    """
    if not matches:
        return "No matches found."
    
    result = []
    match_set = set(matches)
    pattern_len = len(pattern)
    
    for i, char in enumerate(text):
        if i in match_set:
            result.append(f"[{char}]")
        else:
            result.append(char)
    
    return ''.join(result)


def create_performance_chart(performance_data):
    """
    Creates a bar chart comparing algorithm performance.
    
    Args:
        performance_data (dict): Dictionary with algorithm names as keys and times as values
        
    Returns:
        matplotlib.figure.Figure: Figure object
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    algorithms = list(performance_data.keys())
    times = list(performance_data.values())
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    bars = ax.bar(algorithms, times, color=colors[:len(algorithms)], alpha=0.8, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar, time in zip(bars, times):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{time:.6f}s',
                ha='center', va='bottom', fontweight='bold')
    
    ax.set_ylabel('Execution Time (seconds)', fontsize=12, fontweight='bold')
    ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
    ax.set_title('Algorithm Performance Comparison', fontsize=14, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig


def create_comparison_table(performance_data, text_length, pattern_length):
    """
    Creates a formatted comparison table.
    
    Args:
        performance_data (dict): Algorithm performance data
        text_length (int): Length of the text
        pattern_length (int): Length of the pattern
        
    Returns:
        str: Formatted table string
    """
    table = f"""
╔══════════════════════════════════════════════════════════════╗
║        PERFORMANCE COMPARISON REPORT                         ║
╚══════════════════════════════════════════════════════════════╝

Text Length: {text_length} characters
Pattern Length: {pattern_length} characters

┌─────────────────────┬──────────────────┬──────────────────┐
│ Algorithm           │ Time (seconds)   │ Time (μs)        │
├─────────────────────┼──────────────────┼──────────────────┤
"""
    
    for algo, time_sec in sorted(performance_data.items(), key=lambda x: x[1]):
        time_micro = time_sec * 1_000_000
        table += f"│ {algo:19} │ {time_sec:16.6f} │ {time_micro:16.2f} │\n"
    
    # Find fastest
    fastest_algo = min(performance_data.items(), key=lambda x: x[1])
    
    table += f"""└─────────────────────┴──────────────────┴──────────────────┘

Fastest Algorithm: {fastest_algo[0]}
Speed: {fastest_algo[1]:.6f} seconds ({fastest_algo[1] * 1_000_000:.2f} μs)
"""
    
    return table


def get_chart_image_base64(fig):
    """
    Converts a matplotlib figure to base64 encoded image.
    
    Args:
        fig: Matplotlib figure object
        
    Returns:
        str: Base64 encoded image string
    """
    buffer = BytesIO()
    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
    buffer.close()
    return image_base64


def save_plot_as_image(fig, file_path):
    """
    Saves a matplotlib figure as an image file.
    
    Args:
        fig: Matplotlib figure object
        file_path (str): Path where to save the image
        
    Returns:
        tuple: (success, message)
    """
    try:
        fig.savefig(file_path, dpi=300, bbox_inches='tight')
        return True, f"Chart saved: {file_path}"
    except Exception as e:
        return False, f"Error saving chart: {str(e)}"


def create_statistics_summary(matches, text_length, pattern_length, algorithm_name, execution_time):
    """
    Creates a statistics summary for search results.
    
    Args:
        matches (list): List of match indices
        text_length (int): Length of text
        pattern_length (int): Length of pattern
        algorithm_name (str): Name of algorithm used
        execution_time (float): Time taken
        
    Returns:
        dict: Statistics summary
    """
    return {
        "algorithm": algorithm_name,
        "total_matches": len(matches),
        "text_length": text_length,
        "pattern_length": pattern_length,
        "execution_time": execution_time,
        "coverage": (len(matches) * pattern_length / text_length * 100) if text_length > 0 else 0,
        "throughput": text_length / execution_time if execution_time > 0 else 0,
        "first_match": matches[0] if matches else -1,
        "last_match": matches[-1] if matches else -1
    }
