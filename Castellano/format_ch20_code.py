# -*- coding: utf-8 -*-

# Read the file
with open('Chapter 20_ Prioritization.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Process line by line
new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # Check if this is a code table line (starts with | `` and has code)
    if line.strip().startswith('| ``') and len(line) > 200:
        # This is a code block in table format
        # Extract the code content
        code = line.strip()[4:-3]  # Remove | `` at start and `` | at end

        # Check next line for table separator
        if i + 1 < len(lines) and lines[i + 1].strip() == '| :---- |':
            i += 2  # Skip both the code line and separator

            # Now format the code properly - Python code
            new_lines.append('```python\n')

            # Replace common patterns for better formatting
            code = code.replace(' import ', '\nimport ')
            code = code.replace(' from ', '\nfrom ')
            code = code.replace(' class ', '\n\nclass ')
            code = code.replace('    def ', '\n    def ')
            code = code.replace(' # ---', '\n\n# ---')
            code = code.replace(' def ', '\n\ndef ')
            code = code.replace(' async def ', '\n\nasync def ')
            code = code.replace(' if __name__', '\n\nif __name__')

            # Clean up the code
            code_lines = code.split('\n')
            formatted_lines = []

            for code_line in code_lines:
                code_line_stripped = code_line.strip()
                if code_line_stripped:
                    formatted_lines.append(code_line_stripped)

            new_lines.append('\n'.join(formatted_lines) + '\n')
            new_lines.append('```\n')
            continue

    new_lines.append(line)
    i += 1

# Write back
with open('Chapter 20_ Prioritization.md', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Code formatting completed")
