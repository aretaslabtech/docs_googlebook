import re

# Read the file
with open('Chapter 16_ Resource-Aware Optimization.md', 'r', encoding='utf-8') as f:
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

            # Now format the code properly - all are Python blocks
            new_lines.append('```python\n')

            # Replace common patterns for better formatting
            code = code.replace(' from ', '\nfrom ')
            code = code.replace(' import ', '\nimport ')
            code = code.replace(' async def ', '\n\nasync def ')
            code = code.replace(' def ', '\n\ndef ')
            code = code.replace(' class ', '\n\nclass ')
            code = code.replace('    ', '\n    ')
            code = code.replace('"""', '\n    """')

            # Clean up the code
            code_lines = code.split('\n')
            formatted_lines = []
            indent_level = 0

            for code_line in code_lines:
                code_line = code_line.strip()
                if code_line:
                    # Adjust indentation
                    if code_line.startswith('def ') or code_line.startswith('class ') or code_line.startswith('async def '):
                        indent_level = 0
                    elif code_line.startswith('if ') or code_line.startswith('for ') or code_line.startswith('while '):
                        formatted_lines.append('    ' * indent_level + code_line)
                        indent_level += 1
                        continue
                    elif code_line.startswith('return ') or code_line.startswith('yield '):
                        formatted_lines.append('    ' * max(0, indent_level) + code_line)
                        continue

                    formatted_lines.append('    ' * indent_level + code_line if indent_level > 0 else code_line)

            new_lines.append('\n'.join(formatted_lines) + '\n')
            new_lines.append('```\n')
            continue

    new_lines.append(line)
    i += 1

# Write back
with open('Chapter 16_ Resource-Aware Optimization.md', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Code formatting completed")
