#!/usr/bin/env python3
# Script para formatear código Python específico en el libro

import re

def format_specific_code_blocks(content):
    """
    Formatea bloques de código específicos que están mal formateados.
    """
    changes_made = 0
    
    # Formatear el primer bloque problemático
    old_code1 = """```python
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser #
For better security, load environment variables from a .env file #
from dotenv import load_dotenv #
load_dotenv() #
Make sure your OPENAI_API_KEY is set in the .env file #
Initialize the Language Model (using ChatOpenAI is recommended) llm = ChatOpenAI(temperature=0) # ---
Prompt 1: Extract Information --- prompt_extract = ChatPromptTemplate.from_template(
"Extract the technical specifications from the following text:\\n\\n{text_input}" ) # ---
Prompt 2: Transform to JSON --- prompt_transform = ChatPromptTemplate.from_template(
"Transform the following specifications into a JSON object with 'cpu', 'memory', and 'storage' as keys:\\n\\n{specifications}" ) # ---
Build the Chain using LCEL --- #
The StrOutputParser() converts the LLM's message output to a simple string. extraction_chain = prompt_extract | llm | StrOutputParser() #
The full chain passes the output of the extraction chain into the 'specifications' #
variable for the transformation prompt. full_chain = (
{"specifications":
extraction_chain}
| prompt_transform
| llm
| StrOutputParser() ) # ---
Run the Chain --- input_text = "The new laptop model features a 3.5 GHz octa-core processor, 16GB of RAM, and a 1TB NVMe SSD." #
Execute the chain with the input text dictionary. final_result = full_chain.invoke({"text_input": input_text}) print("\\n--- Final JSON Output ---") print(final_result)
```"""

    new_code1 = """```python
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# For better security, load environment variables from a .env file
# from dotenv import load_dotenv
# load_dotenv()

# Make sure your OPENAI_API_KEY is set in the .env file

# Initialize the Language Model (using ChatOpenAI is recommended)
llm = ChatOpenAI(temperature=0)

# --- Prompt 1: Extract Information ---
prompt_extract = ChatPromptTemplate.from_template(
    "Extract the technical specifications from the following text:\\n\\n{text_input}"
)

# --- Prompt 2: Transform to JSON ---
prompt_transform = ChatPromptTemplate.from_template(
    "Transform the following specifications into a JSON object with 'cpu', 'memory', and 'storage' as keys:\\n\\n{specifications}"
)

# --- Build the Chain using LCEL ---
# The StrOutputParser() converts the LLM's message output to a simple string.
extraction_chain = prompt_extract | llm | StrOutputParser()

# The full chain passes the output of the extraction chain into the 'specifications'
# variable for the transformation prompt.
full_chain = (
    {"specifications": extraction_chain}
    | prompt_transform
    | llm
    | StrOutputParser()
)

# --- Run the Chain ---
input_text = "The new laptop model features a 3.5 GHz octa-core processor, 16GB of RAM, and a 1TB NVMe SSD."

# Execute the chain with the input text dictionary.
final_result = full_chain.invoke({"text_input": input_text})

print("\\n--- Final JSON Output ---")
print(final_result)
```"""

    if old_code1 in content:
        content = content.replace(old_code1, new_code1)
        changes_made += 1
        print("Formateado bloque de código 1")
    
    return content, changes_made

def main():
    file_path = "Libro_Completo_Agentes_Inteligentes.md"
    
    # Leer el archivo
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"Procesando archivo: {len(content)} caracteres")
    
    # Formatear código específico
    formatted_content, changes = format_specific_code_blocks(content)
    
    if changes > 0:
        # Escribir el archivo formateado
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(formatted_content)
        
        print(f"Formateo específico completado. Cambios realizados: {changes}")
    else:
        print("No se encontraron bloques de código específicos para formatear.")

if __name__ == "__main__":
    main()