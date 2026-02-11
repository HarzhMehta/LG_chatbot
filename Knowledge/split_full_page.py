"""
Script to parse the _FULL_PAGE_TEXT.txt file and split it into 
separate topic-wise markdown files in the Split_2 folder.
Version 2: Improved splitting based on Credit lines.
"""

import os
import re

# Paths
INPUT_FILE = r"d:\CLG\OpenSrc\liquidgalaxy\GeminiCompetition\newProj\Knowledge\LG_Wiki_Docs\_FULL_PAGE_TEXT.txt"
OUTPUT_DIR = r"d:\CLG\OpenSrc\liquidgalaxy\GeminiCompetition\newProj\Knowledge\Split_2"

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

def sanitize_filename(title):
    """Convert a title to a valid filename."""
    # Remove invalid characters for filenames
    sanitized = re.sub(r'[<>:"/\\|?*]', '', title)
    # Replace spaces and special chars with underscores
    sanitized = re.sub(r'[\s\-]+', '_', sanitized)
    # Remove multiple underscores
    sanitized = re.sub(r'_+', '_', sanitized)
    # Strip leading/trailing underscores
    sanitized = sanitized.strip('_')
    # Limit filename length
    if len(sanitized) > 80:
        sanitized = sanitized[:80]
    return sanitized

def extract_sections(content):
    """
    Extract sections from the content based on the Credit lines.
    Each topic ends with "Credit : Author Name" followed by blank lines.
    """
    sections = []
    
    # Split by the Credit pattern - this marks the end of each section
    # Pattern: Credit : Name followed by blank lines then new section starts
    pattern = r'\n\nCredit\s*:\s*([A-Za-z\s\-_]+)\s*\n\n\n'
    
    # Find all matches
    parts = re.split(pattern, content)
    
    # Parts alternates between: content, author, content, author, ...
    # We need to reconstruct sections with their credits
    current_section = ""
    for i, part in enumerate(parts):
        if i % 2 == 0:  # This is content
            current_section = part
        else:  # This is an author name
            if current_section.strip():
                section_with_credit = current_section.strip() + f"\n\nCredit : {part.strip()}"
                sections.append(section_with_credit)
            current_section = ""
    
    # Handle any remaining content without a credit
    if current_section.strip():
        sections.append(current_section.strip())
    
    return sections

def get_section_title(section_text):
    """Extract the title from a section (first non-empty line)."""
    lines = section_text.strip().split('\n')
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith('Credit'):
            return stripped
    return "Untitled"

def clean_title_for_filename(title):
    """Create a clean, meaningful filename from the title."""
    # Remove common prefixes/suffixes
    title = title.strip()
    # Remove trailing colons and question marks
    title = title.rstrip(':?')
    # Remove leading numbers and dots
    title = re.sub(r'^[\d\.\-\s]+', '', title)
    return title

def main():
    print(f"Reading: {INPUT_FILE}")
    
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove Windows line endings
    content = content.replace('\r\n', '\n')
    
    # Split by Credit markers
    sections = extract_sections(content)
    
    print(f"Found {len(sections)} sections")
    
    # Clear the output directory first
    for existing_file in os.listdir(OUTPUT_DIR):
        filepath = os.path.join(OUTPUT_DIR, existing_file)
        if os.path.isfile(filepath):
            os.remove(filepath)
    
    # Track filenames to handle duplicates
    used_filenames = {}
    
    for i, section in enumerate(sections):
        title = get_section_title(section)
        clean_title = clean_title_for_filename(title)
        
        # Skip the table of contents (first section if it's just a list of titles)
        if i == 0:
            lines = [l.strip() for l in section.split('\n') if l.strip()]
            # TOC has many short lines, no "Credit" marker
            if 'Credit' not in section and len(lines) > 50:
                avg_len = sum(len(l) for l in lines) / max(len(lines), 1)
                if avg_len < 60:
                    print(f"Skipping Table of Contents section")
                    continue
        
        # Create filename from title
        filename_base = sanitize_filename(clean_title)
        if not filename_base or len(filename_base) < 3:
            filename_base = f"section_{i+1:03d}"
        
        # Handle duplicate filenames
        if filename_base in used_filenames:
            used_filenames[filename_base] += 1
            filename = f"{filename_base}_{used_filenames[filename_base]}.md"
        else:
            used_filenames[filename_base] = 1
            filename = f"{filename_base}.md"
        
        # Add index prefix for better ordering
        idx = i + 1
        filename = f"{idx:03d}_{filename}"
        
        # Write section to file
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Format as markdown with proper heading
        md_content = f"# {title}\n\n{section}"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)
        
        print(f"Created: {filename}")
    
    print(f"\nDone! Created {len(sections)} files in: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
