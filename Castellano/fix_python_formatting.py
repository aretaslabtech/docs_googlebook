#!/usr/bin/env python3
# Script para formatear código Python que está en una sola línea

import re

def format_python_code(content):
    """
    Busca bloques de código Python que están mal formateados (en una sola línea)
    y los formatea correctamente.
    """
    changes_made = 0
    
    # Buscar bloques de Python muy largos en una sola línea
    def format_long_python_block(match):
        nonlocal changes_made
        code = match.group(1)
        
        # Solo formatear si la línea es muy larga (más de 120 caracteres)
        if len(code) < 120:
            return match.group(0)
        
        # Formatear el código Python
        formatted_code = format_single_line_python(code)
        changes_made += 1
        return f"```python\n{formatted_code}\n```"
    
    # Buscar bloques ```python\n[código muy largo]\n```
    pattern = r'```python\n([^\n`]+(?:\n[^\n`]*)*?)\n```'
    content = re.sub(pattern, format_long_python_block, content, flags=re.MULTILINE | re.DOTALL)
    
    return content, changes_made

def format_single_line_python(code):
    """
    Formatea código Python que está en una sola línea o mal formateado.
    """
    # Si no tiene saltos de línea y es muy largo, necesita formateo
    if '\n' not in code and len(code) > 120:
        # Agregar saltos de línea después de ciertos tokens
        formatted = code
        
        # Agregar salto después de imports
        formatted = re.sub(r'(import [^#\n]+?)(\s+from\s+)', r'\1\n\2', formatted)
        formatted = re.sub(r'(from [^#\n]+? import [^#\n]+?)(\s+import\s+)', r'\1\n\2', formatted)
        formatted = re.sub(r'(import [^#\n]+?)(\s+import\s+)', r'\1\n\2', formatted)
        
        # Agregar salto después de comentarios
        formatted = re.sub(r'(#[^#\n]*?)(\s+[a-zA-Z_])', r'\1\n\2', formatted)
        
        # Agregar salto después de definiciones de funciones/clases
        formatted = re.sub(r'(def [^:]+:)(\s+[^#])', r'\1\n    \2', formatted)
        formatted = re.sub(r'(class [^:]+:)(\s+[^#])', r'\1\n    \2', formatted)
        
        # Agregar salto después de try/except/if/for/while
        formatted = re.sub(r'(try:)(\s+[^#])', r'\1\n    \2', formatted)
        formatted = re.sub(r'(except[^:]*:)(\s+[^#])', r'\1\n    \2', formatted)
        formatted = re.sub(r'(if [^:]+:)(\s+[^#])', r'\1\n    \2', formatted)
        formatted = re.sub(r'(for [^:]+:)(\s+[^#])', r'\1\n    \2', formatted)
        formatted = re.sub(r'(while [^:]+:)(\s+[^#])', r'\1\n    \2', formatted)
        
        # Si todavía es muy largo, intentar más formatos
        if len(formatted) > 200:
            # Separar por espacios múltiples que indican separación de statements
            parts = re.split(r'\s{2,}', formatted)
            if len(parts) > 1:
                formatted = '\n'.join(parts)
        
        return formatted
    
    return code

def main():
    file_path = "Libro_Completo_Agentes_Inteligentes.md"
    
    # Leer el archivo
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"Archivo original: {len(content)} caracteres")
    
    # Formatear código
    formatted_content, changes = format_python_code(content)
    
    if changes > 0:
        # Escribir el archivo formateado
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(formatted_content)
        
        print(f"Código Python formateado. Cambios realizados: {changes}")
    else:
        print("No se encontraron bloques de código Python que necesiten formateo.")

if __name__ == "__main__":
    main()