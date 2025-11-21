#!/usr/bin/env python3
from bs4 import BeautifulSoup
import os
import sys
import re

def clean_html(html_content):
    """
    Clean HTML by:
    1. Removing empty tags (those without any text content)
    2. Removing class, id, and aria-label attributes
    3. Removing svg and img tags completely
    """
    # Parse the HTML
    soup = BeautifulSoup(html_content, 'html.parser')

    # Remove svg and img tags completely
    for tag in soup.find_all(['svg', 'img']):
        tag.decompose()

    # Function to check if tag is empty (no text content)
    def is_empty_tag(tag):
        # Check if the tag has no text or contains only whitespace
        tag_text = tag.get_text(strip=True)
        if not tag_text:
            # Make sure it's not a self-closing tag like <br> or <hr>
            if tag.name not in ['br', 'hr', 'input', 'meta', 'link']:
                return True
        return False

    # Remove empty tags (bottom-up to avoid issues)
    empty_tags = []
    for tag in soup.find_all():
        if is_empty_tag(tag):
            empty_tags.append(tag)
    
    # Remove from last to first to avoid changing the structure while iterating
    for tag in reversed(empty_tags):
        tag.decompose()

    # Remove class, id, and aria-label attributes from all remaining tags
    for tag in soup.find_all():
        if tag.has_attr('class'):
            del tag['class']
        if tag.has_attr('id'):
            del tag['id']
        if tag.has_attr('aria-label'):
            del tag['aria-label']

    return str(soup)

def process_file(file_path, output_path=None):
    """Process an HTML file and save the cleaned version"""
    if not output_path:
        # Create output path based on input file
        filename, ext = os.path.splitext(file_path)
        output_path = f"{filename}_cleaned{ext}"
    
    with open(file_path, 'r', encoding='utf-8') as file:
        html_content = file.read()
    
    cleaned_html = clean_html(html_content)
    
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(cleaned_html)
    
    print(f"Cleaned HTML saved to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python html_cleaner.py <input_html_file> [output_html_file]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)
    
    process_file(input_file, output_file) 