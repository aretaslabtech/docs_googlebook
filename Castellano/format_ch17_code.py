# -*- coding: utf-8 -*-

# Read the file
with open('Chapter 17_ Reasoning Techniques.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Process line by line
new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # Check if this is a code table line (starts with | ` and has code)
    if line.strip().startswith('| `') and len(line) > 200:
        # This is a code block in table format
        # Extract the code content
        code = line.strip()[3:-3]  # Remove | ` at start and ` | at end

        # Check next line for table separator
        if i + 1 < len(lines) and lines[i + 1].strip() == '| :---- |':
            i += 2  # Skip both the code line and separator

            # Now format the code properly
            # First code block is Python (CoT example)
            # Second code block is Python (Self-correction example)
            new_lines.append('```python\n')

            # Replace common patterns for better formatting
            code = code.replace(' from ', '\nfrom ')
            code = code.replace(' import ', '\nimport ')
            code = code.replace(' async def ', '\n\nasync def ')
            code = code.replace(' def ', '\n\ndef ')
            code = code.replace(' class ', '\n\nclass ')

            # For long strings, split on sentences
            # Split on periods followed by spaces (but preserve the period)
            import re

            # Break long strings at sentence boundaries
            code = re.sub(r'\. ([A-Z])', r'.\n    \1', code)

            # Fix indentation for strings
            code = code.replace('"""', '\n    """')

            # Clean up the code
            code_lines = code.split('\n')
            formatted_lines = []

            for code_line in code_lines:
                code_line = code_line.strip()
                if code_line:
                    formatted_lines.append(code_line)

            new_lines.append('\n'.join(formatted_lines) + '\n')
            new_lines.append('```\n')
            continue

    new_lines.append(line)
    i += 1

# Write back
with open('Chapter 17_ Reasoning Techniques.md', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Code formatting completed")
