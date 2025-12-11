#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para combinar todos los capítulos markdown en un único archivo.
"""

import os
import re
from pathlib import Path

def get_chapter_files(directory):
    """
    Obtiene todos los archivos de capítulos en orden numérico.
    """
    chapter_files = []
    
    # Patrón para encontrar archivos de capítulos
    chapter_pattern = re.compile(r'^Chapter (\d+)_.*\.md$')
    
    # Buscar todos los archivos de capítulos
    for filename in os.listdir(directory):
        match = chapter_pattern.match(filename)
        if match:
            chapter_num = int(match.group(1))
            chapter_files.append((chapter_num, filename))
    
    # Ordenar por número de capítulo
    chapter_files.sort(key=lambda x: x[0])
    
    return [filename for _, filename in chapter_files]

def read_markdown_file(filepath):
    """
    Lee un archivo markdown y devuelve su contenido.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except Exception as e:
        print(f"Error leyendo {filepath}: {e}")
        return None

def combine_chapters(input_directory, output_file):
    """
    Combina todos los capítulos en un único archivo markdown.
    """
    input_path = Path(input_directory)
    chapter_files = get_chapter_files(input_directory)
    
    print(f"Encontrados {len(chapter_files)} capítulos:")
    for filename in chapter_files:
        print(f"  - {filename}")
    
    combined_content = []
    
    # Agregar título principal y tabla de contenidos
    combined_content.append("# Libro Completo: Patrones de Diseño para Agentes Inteligentes\n\n")
    
    # Tabla de contenidos
    combined_content.append("## Tabla de Contenidos\n\n")
    for i, filename in enumerate(chapter_files, 1):
        # Extraer el título del capítulo del nombre del archivo
        chapter_title = filename.replace('Chapter ', 'Capítulo ').replace('.md', '').replace('_', ': ', 1)
        combined_content.append(f"{i}. [{chapter_title}](#capítulo-{i})\n")
    
    combined_content.append("\n---\n\n")
    
    # Combinar contenido de todos los capítulos
    for i, filename in enumerate(chapter_files, 1):
        filepath = input_path / filename
        print(f"Procesando: {filename}")
        
        content = read_markdown_file(filepath)
        if content is None:
            continue
        
        # Agregar separador entre capítulos
        if i > 1:
            combined_content.append("\n\n---\n\n")
        
        # Agregar ancla para navegación
        combined_content.append(f'<a id="capítulo-{i}"></a>\n\n')
        
        # Procesar el contenido del capítulo
        # Ajustar niveles de encabezados y manejar referencias de imágenes
        lines = content.split('\n')
        processed_lines = []
        
        for line in lines:
            # Ajustar encabezados
            if line.startswith('#'):
                # Contar el número de #
                hash_count = 0
                for char in line:
                    if char == '#':
                        hash_count += 1
                    else:
                        break
                
                # Agregar un nivel adicional (pero máximo 6)
                if hash_count < 6:
                    line = '#' + line
            
            # Manejar referencias de imágenes para evitar duplicados
            # Cambiar [image1] por [image1_ch{i}], etc.
            if line.strip().startswith('![]') or line.strip().startswith('[image'):
                # Reemplazar referencias de imágenes
                line = re.sub(r'\[image(\d+)\]', rf'[image\1_ch{i}]', line)
            
            processed_lines.append(line)
        
        combined_content.append('\n'.join(processed_lines))
    
    # Escribir el archivo combinado
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(''.join(combined_content))
        print(f"\n✅ Archivo combinado creado exitosamente: {output_file}")
        
        # Mostrar estadísticas
        total_lines = len(''.join(combined_content).split('\n'))
        total_chars = len(''.join(combined_content))
        print(f"📊 Estadísticas:")
        print(f"  - Capítulos combinados: {len(chapter_files)}")
        print(f"  - Total de líneas: {total_lines:,}")
        print(f"  - Total de caracteres: {total_chars:,}")
        
    except Exception as e:
        print(f"❌ Error escribiendo el archivo combinado: {e}")

def main():
    """
    Función principal del script.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_file = os.path.join(current_dir, "Libro_Completo_Agentes_Inteligentes.md")
    
    print("🔄 Iniciando combinación de capítulos...")
    print(f"📁 Directorio de entrada: {current_dir}")
    print(f"📄 Archivo de salida: {output_file}")
    print()
    
    combine_chapters(current_dir, output_file)

if __name__ == "__main__":
    main()