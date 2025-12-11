import re

# Read the file
with open('Chapter 15_ Inter-Agent Communication (A2A).md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Process line by line
new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # Check if this is a code table line (starts with | ` and has lots of code)
    if line.strip().startswith('| `') and len(line) > 200:
        # This is a code block in table format
        # Extract the code content
        code = line.strip()[3:-3]  # Remove | ` at start and ` | at end

        # Check next line for table separator
        if i + 1 < len(lines) and lines[i + 1].strip() == '| :---- |':
            i += 2  # Skip both the code line and separator

            # Now format the code properly
            if 'import datetime' in code or 'def main(' in code:
                # Python code
                new_lines.append('```python\n')
                # Split and format Python code
                code = code.replace('    ', '\n    ')
                code = code.replace(' from ', '\nfrom ')
                code = code.replace(' import ', '\nimport ')
                code = code.replace(' async def ', '\n\nasync def ')
                code = code.replace(' def ', '\n\ndef ')
                code = code.replace('"""', '\n    """')
                new_lines.append(code + '\n')
                new_lines.append('```\n')
            elif '"jsonrpc"' in code:
                # JSON code
                new_lines.append('```json\n')
                # Format JSON
                code = code.replace('{  ', '{\n    ')
                code = code.replace(',  ', ',\n    ')
                code = code.replace(' }', '\n}')
                code = code.replace('[  ', '[\n        ')
                code = code.replace(']  ', '\n    ]')
                new_lines.append(code + '\n')
                new_lines.append('```\n')
            else:
                # Keep as is
                new_lines.append(line)
            continue

    new_lines.append(line)
    i += 1

# Write back
with open('Chapter 15_ Inter-Agent Communication (A2A).md', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Formatting completed")
