# Read the file
with open('Chapter 16_ Resource-Aware Optimization.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Translation mappings for Key Takeaways and Conclusions
translations = {
    "* Resource-Aware Optimization is Essential": "* La Optimización Consciente de Recursos es Esencial",
    "Intelligent agents can manage computational": "Los agentes inteligentes pueden gestionar recursos computacionales",
    "Decisions regarding model usage": "Las decisiones respecto al uso del modelo",
    "* Multi-Agent Architecture for Scalability": "* Arquitectura Multi-Agente para Escalabilidad",
    "Google's ADK provides a multi-agent framework": "El ADK de Google proporciona un framework multi-agente",
    "Different agents (answering, routing, critique) handle specific tasks": "Diferentes agentes (respondedor, enrutador, crítico) manejan tareas específicas",
    "* Dynamic, LLM-Driven Routing": "* Enrutamiento Dinámico Impulsado por LLM",
    "A Router Agent directs queries": "Un Agente Enrutador dirige consultas",
    "This optimizes cost and performance": "Esto optimiza costo y rendimiento",
    "* Critique Agent Functionality": "* Funcionalidad del Agente Crítico",
    "A dedicated Critique Agent provides feedback": "Un Agente Crítico dedicado proporciona retroalimentación",
    "* Optimization Through Feedback and Flexibility": "* Optimización a través de Retroalimentación y Flexibilidad",
    "Evaluation capabilities for critique": "Las capacidades de evaluación para crítica",
    "* Additional Resource-Aware Optimizations": "* Optimizaciones Adicionales Conscientes de Recursos",
    "Other methods include": "Otros métodos incluyen",
    "Resource-aware optimization is essential": "La optimización consciente de recursos es esencial",
    "enabling efficient operation": "habilitando operación eficiente",
    "Techniques such as dynamic model switching": "Técnicas como cambio dinámico de modelo",
    "Advanced strategies, including": "Estrategias avanzadas, incluyendo",
    "Integrating these optimization principles": "Integrar estos principios de optimización",
    "# References": "# Referencias",
}

# Process the file
result = []
for line in lines:
    new_line = line
    for eng, spa in translations.items():
        if eng in line:
            new_line = new_line.replace(eng, spa)
    result.append(new_line)

# Write back
with open('Chapter 16_ Resource-Aware Optimization.md', 'w', encoding='utf-8') as f:
    f.writelines(result)

print("Translation completed")
