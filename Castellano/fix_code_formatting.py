#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para corregir el formateo de código en el libro completo.
Convierte tablas mal formateadas con código en bloques de código apropiados.
"""

import re

def fix_code_formatting(filepath):
    """
    Corrige el formateo de código en el archivo markdown.
    """
    print(f"Leyendo archivo: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Contador de cambios
    changes_made = 0
    
    # Patrón para detectar código en formato de tabla
    # Busca líneas que empiecen con | ` y terminen con ` |
    code_table_pattern = r'^\| `([^`]+)` \|\s*$\n^\| :[-]+.*\|\s*$'
    
    def replace_code_table(match):
        nonlocal changes_made
        code_content = match.group(1)
        changes_made += 1
        
        # Determinar el tipo de código
        if any(keyword in code_content for keyword in ['import ', 'def ', 'class ', 'from ', 'pip install']):
            if 'pip install' in code_content:
                return f"```bash\n{code_content}\n```"
            else:
                # Formatear código Python correctamente
                formatted_code = format_python_code(code_content)
                return f"```python\n{formatted_code}\n```"
        elif code_content.strip().startswith('{') and code_content.strip().endswith('}'):
            formatted_json = format_json_code(code_content)
            return f"```json\n{formatted_json}\n```"
        else:
            return f"```\n{code_content}\n```"
    
    # Aplicar el reemplazo
    content = re.sub(code_table_pattern, replace_code_table, content, flags=re.MULTILINE)
    
    # Patrón más específico para código muy largo en tablas
    long_code_pattern = r'^\| `([^`]*(?:import|def|class|from)[^`]*)` \|\s*$\n^\| :[-]+.*\|\s*$'
    
    def replace_long_code(match):
        nonlocal changes_made
        code_content = match.group(1)
        changes_made += 1
        
        # Formatear código Python correctamente
        formatted_code = format_python_code(code_content)
        return f"```python\n{formatted_code}\n```"
    
    # Aplicar el reemplazo para código largo
    content = re.sub(long_code_pattern, replace_long_code, content, flags=re.MULTILINE)
    
    # Patrón para bloques de código con `` al inicio
    double_backtick_pattern = r'^\| ``([^`]+)`` \|\s*$\n^\| :[-]+.*\|\s*$'
    
    def replace_double_backtick(match):
        nonlocal changes_made
        code_content = match.group(1)
        changes_made += 1
        
        # Formatear código Python correctamente
        formatted_code = format_python_code(code_content)
        return f"```python\n{formatted_code}\n```"
    
    # Aplicar el reemplazo para bloques con doble backtick
    content = re.sub(double_backtick_pattern, replace_double_backtick, content, flags=re.MULTILINE)
    
    print(f"Cambios realizados: {changes_made}")
    
    if changes_made > 0:
        # Guardar el archivo corregido
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"✅ Archivo actualizado: {filepath}")
    else:
        print("ℹ️ No se encontraron problemas de formateo")
    
    return changes_made

def format_python_code(code_content):
    """
    Formatea código Python para que sea más legible.
    """
    # Limpiar y formatear el código
    code_content = code_content.strip()
    
    # Reemplazar patrones comunes para mejorar la legibilidad
    replacements = [
        # Imports
        (r'\s+(import\s+)', r'\n\1'),
        (r'\s+(from\s+)', r'\n\1'),
        
        # Definiciones
        (r'\s+(def\s+)', r'\n\n\1'),
        (r'\s+(class\s+)', r'\n\n\1'),
        (r'\s+(async\s+def\s+)', r'\n\n\1'),
        
        # Comentarios y secciones
        (r'\s+(#\s*---)', r'\n\n\1'),
        (r'#\s*Copyright', r'\n# Copyright'),
        
        # Estructuras de control
        (r'\s+(if\s+__name__\s*==\s*["\']__main__["\']:)', r'\n\n\1'),
        (r'\s+(try:)', r'\n\1'),
        (r'\s+(except\s+)', r'\n\1'),
        (r'\s+(finally:)', r'\n\1'),
        (r'\s+(for\s+)', r'\n\1'),
        (r'\s+(while\s+)', r'\n\1'),
        (r'\s+(if\s+(?!__name__))', r'\n\1'),
        (r'\s+(elif\s+)', r'\n\1'),
        (r'\s+(else:)', r'\n\1'),
        
        # Print statements y returns
        (r'\s+(print\s*\()', r'\n    \1'),
        (r'\s+(return\s+)', r'\n    \1'),
        
        # Funciones especiales
        (r'\s+(await\s+)', r'\n        \1'),
        
        # Limpieza de espacios múltiples
        (r'\n\s*\n\s*\n', r'\n\n'),
        (r'^\s+', ''),  # Eliminar espacios al inicio
    ]
    
    for pattern, replacement in replacements:
        code_content = re.sub(pattern, replacement, code_content)
    
    # Ajustar indentación básica
    lines = code_content.split('\n')
    formatted_lines = []
    indent_level = 0
    
    for line in lines:
        line = line.strip()
        if not line:
            formatted_lines.append('')
            continue
            
        # Ajustar indentación basada en el contenido
        if line.startswith(('def ', 'class ', 'async def ', 'if __name__')):
            indent_level = 0
        elif line.startswith(('if ', 'for ', 'while ', 'try:', 'with ')):
            if indent_level == 0:
                indent_level = 1
        elif line.startswith(('except ', 'finally:', 'else:')):
            pass  # Mantener el mismo nivel
        elif line.startswith(('"""', "'''")):
            pass  # Mantener el mismo nivel para docstrings
        elif line.startswith('#'):
            pass  # Mantener comentarios sin indentación adicional
        elif any(line.startswith(prefix) for prefix in ['import ', 'from ']):
            indent_level = 0
        else:
            if indent_level == 0 and not line.startswith(('def ', 'class ', 'import ', 'from ', '#')):
                indent_level = 1
        
        # Aplicar indentación
        if indent_level > 0 and not line.startswith('#') and not line.startswith(('def ', 'class ', 'async def ')):
            formatted_lines.append('    ' * indent_level + line)
        else:
            formatted_lines.append(line)
    
    return '\n'.join(formatted_lines)

def format_json_code(json_content):
    """
    Formatea código JSON para que sea más legible.
    """
    # Limpiar y formatear JSON
    json_content = json_content.strip()
    
    # Reemplazos básicos para mejorar legibilidad
    replacements = [
        (r'{\s*"', r'{\n  "'),
        (r'",\s*"', r'",\n  "'),
        (r':\s*"([^"]*)",', r': "\1",'),
        (r':\s*"([^"]*)"(\s*})', r': "\1"\n\2'),
        (r'}\s*}', r'  }\n}'),
        (r'\[\s*{', r'[\n    {'),
        (r'},\s*{', r'},\n    {'),
        (r'}\s*\]', r'    }\n  ]'),
    ]
    
    for pattern, replacement in replacements:
        json_content = re.sub(pattern, replacement, json_content)
    
    return json_content

def main():
    """
    Función principal del script.
    """
    filepath = "Libro_Completo_Agentes_Inteligentes.md"
    
    print("🔧 Iniciando corrección de formateo de código...")
    print(f"📄 Archivo objetivo: {filepath}")
    print()
    
    changes = fix_code_formatting(filepath)
    
    print()
    print("✨ Proceso completado")
    print(f"📊 Total de bloques corregidos: {changes}")

if __name__ == "__main__":
    main()