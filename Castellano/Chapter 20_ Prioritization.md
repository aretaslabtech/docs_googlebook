# Capítulo 20: Priorización

En entornos complejos y dinámicos, Los agentes encuentran frecuentemente numerosas acciones potenciales, objetivos en conflicto, y recursos limitados. Sin un proceso definido para determinar la acción subsecuente, los agentes pueden experimentar eficiencia reducida, retrasos operacionales, o fallas para alcanzar objetivos clave. El patrón de priorización aborda este problema habilitando a los agentes a evaluar y clasificar tareas, objetivos o acciones basado en su significancia, urgencia, dependencias, y criterios establecidos. Esto asegura que los agentes concentren esfuerzos en las tareas más críticas, resultando en efectividad mejorada y alineación de objetivos.

# Vista General del Patrón de Priorización

Los agentes emplean priorización para gestionar efectivamente tareas, objetivos y sub-objetivos, guiando acciones subsecuentes. Este proceso facilita toma de decisiones informada al abordar múltiples demandas, priorizando actividades vitales o urgentes sobre aquellas menos críticas. Es particularmente relevante en escenarios del mundo real donde los recursos están restringidos, el tiempo es limitado, y los objetivos pueden estar en conflicto.

Los aspectos fundamentales de la priorización de agente típicamente involucran varios elementos. Primero, la definición de criterios establece las reglas o métricas para evaluación de tareas. Estos pueden incluir urgencia (sensibilidad temporal de la tarea), importancia (impacto en el objetivo primario), dependencias (si la tarea es un prerequisito para otras), disponibilidad de recursos (preparación de herramientas o información necesaria), análisis costo/beneficio (esfuerzo versus resultado esperado), y preferencias de usuario para agentes personalizados. Segundo, la evaluación de tarea involucra evaluar cada tarea potencial contra estos criterios definidos, utilizando métodos que van desde reglas simples a puntuación compleja o razonamiento por LLMs. Tercero, lógica de programación o selección se refiere al algoritmo que, basado en las evaluaciones, selecciona la próxima acción óptima o secuencia de tarea, potencialmente utilizando una cola o un componente de planificación avanzado. Finalmente, re-priorización dinámica permite al agente modificar prioridades conforme las circunstancias cambian, como la emergencia de un nuevo evento crítico o una fecha límite que se aproxima, asegurando adaptabilidad y capacidad de respuesta del agente.

La priorización puede ocurrir a varios niveles: seleccionar un objetivo general (priorización de objetivo de alto nivel), ordenar pasos dentro de un plan (priorización de sub-tarea), o elegir la próxima acción inmediata de opciones disponibles (selección de acción). Priorización efectiva habilita a agentes a exhibir comportamiento más inteligente, eficiente y robusto, especialmente en entornos complejos de múltiples objetivos. Esto refleja organización de equipo humano, donde gerentes priorizan tareas considerando entrada de todos los miembros.

# Aplicaciones Prácticas y Casos de Uso

En varias aplicaciones del mundo real, agentes IA demuestran un uso sofisticado de priorización para hacer decisiones oportunas y efectivas. 

* **Soporte al Cliente Automatizado**: Agentes priorizan solicitudes urgentes, como reportes de interrupción de sistema, sobre asuntos rutinarios, como restablecimientos de contraseña. También pueden dar tratamiento preferencial a clientes de alto valor.  
* **Computación en la Nube**: IA gestiona y programa recursos priorizando asignación a aplicaciones críticas durante demanda pico, mientras relega trabajos por lotes menos urgentes a horas valle para optimizar costos.  
* **Sistemas de Conducción Autónoma**: Priorizan continuamente acciones para asegurar seguridad y eficiencia. Por ejemplo, frenar para evitar una colisión tiene precedencia sobre mantener disciplina de carril u optimizar eficiencia de combustible.  
* **Trading Financiero**: Bots priorizan operaciones analizando factores como condiciones de mercado, tolerancia al riesgo, márgenes de ganancia, y noticias en tiempo real, habilitando ejecución inmediata de transacciones de alta prioridad.  
* **Gestión de Proyectos**: Agentes IA priorizan tareas en un tablero de proyecto basado en fechas límite, dependencias, disponibilidad de equipo, e importancia estratégica.  
* **Ciberseguridad**: Agentes monitoreando tráfico de red priorizan alertas evaluando severidad de amenaza, impacto potencial, y criticidad de activo, asegurando respuestas inmediatas a las amenazas más peligrosas.  
* **IAs Asistentes Personales**: Utilizan priorización para gestionar vidas diarias, organizando eventos de calendario, recordatorios, y notificaciones según importancia definida por usuario, fechas límite que se aproximan, y contexto actual.

Estos ejemplos ilustran colectivamente cómo la capacidad de priorizar es fundamental para el rendimiento mejorado y capacidades de toma de decisiones de agentes IA a través de un amplio espectro de situaciones.

# Ejemplo de Código Práctico

Lo siguiente demuestra el desarrollo de un agente IA Gestor de Proyectos usando LangChain. Este agente facilita la creación, priorización, y asignación de tareas a miembros del equipo, ilustrando la aplicación de modelos de lenguaje grandes con herramientas a medida para gestión de proyectos automatizada.

```python
import os
import asyncio
from typing import List, Optional, Dict, Type
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.memory import ConversationBufferMemory

# --- 0. Configuration and Setup ---
# Loads the OPENAI_API_KEY from the .env file.
load_dotenv()

# The ChatOpenAI client automatically picks up the API key from the environment.
llm = ChatOpenAI(temperature=0.5, model="gpt-4o-mini")
# --- 1. Task Management System ---
class Task(BaseModel):
    """Represents a single task in the system."""
    id: str
    description: str
    priority: Optional[str] = None  # P0, P1, P2
    assigned_to: Optional[str] = None  # Name of the worker

class SuperSimpleTaskManager:
    """An efficient and robust in-memory task manager."""
    
    def __init__(self):
        # Use a dictionary for O(1) lookups, updates, and deletions.
        self.tasks: Dict[str, Task] = {}
        self.next_task_id = 1
    def create_task(self, description: str) -> Task:
        """Creates and stores a new task."""
        task_id = f"TASK-{self.next_task_id:03d}"
        new_task = Task(id=task_id, description=description)
        self.tasks[task_id] = new_task
        self.next_task_id += 1
        print(f"DEBUG: Task created - {task_id}: {description}")
        return new_task
    def update_task(self, task_id: str, **kwargs) -> Optional[Task]:
        """Safely updates a task using Pydantic's model_copy."""
        task = self.tasks.get(task_id)
        if task:
            # Use model_copy for type-safe updates.
            update_data = {k: v for k, v in kwargs.items() if v is not None}
            updated_task = task.model_copy(update=update_data)
            self.tasks[task_id] = updated_task
            print(f"DEBUG: Task {task_id} updated with {update_data}")
            return updated_task
        
        print(f"DEBUG: Task {task_id} not found for update.")
        return None
    def list_all_tasks(self) -> str:
        """Lists all tasks currently in the system."""
        if not self.tasks:
            return "No tasks in the system."
        
        task_strings = []
        for task in self.tasks.values():
            task_strings.append(
                f"ID: {task.id}, Desc: '{task.description}', "
                f"Priority: {task.priority or 'N/A'}, "
                f"Assigned To: {task.assigned_to or 'N/A'}"
            )
        return "Current Tasks:\n" + "\n".join(task_strings)

task_manager = SuperSimpleTaskManager()
# --- 2. Tools for the Project Manager Agent ---
# Use Pydantic models for tool arguments for better validation and clarity.

class CreateTaskArgs(BaseModel):
    description: str = Field(description="A detailed description of the task.")

class PriorityArgs(BaseModel):
    task_id: str = Field(description="The ID of the task to update, e.g., 'TASK-001'.")
    priority: str = Field(description="The priority to set. Must be one of: 'P0', 'P1', 'P2'.")

class AssignWorkerArgs(BaseModel):
    task_id: str = Field(description="The ID of the task to update, e.g., 'TASK-001'.")
    worker_name: str = Field(description="The name of the worker to assign the task to.")
def create_new_task_tool(description: str) -> str:
    """Creates a new project task with the given description."""
    task = task_manager.create_task(description)
    return f"Created task {task.id}: '{task.description}'."

def assign_priority_to_task_tool(task_id: str, priority: str) -> str:
    """Assigns a priority (P0, P1, P2) to a given task ID."""
    if priority not in ["P0", "P1", "P2"]:
        return "Invalid priority. Must be P0, P1, or P2."
    task = task_manager.update_task(task_id, priority=priority)
    return f"Assigned priority {priority} to task {task.id}." if task else f"Task {task_id} not found."

def assign_task_to_worker_tool(task_id: str, worker_name: str) -> str:
    """Assigns a task to a specific worker."""
    task = task_manager.update_task(task_id, assigned_to=worker_name)
    return f"Assigned task {task.id} to {worker_name}." if task else f"Task {task_id} not found." # All tools the PM agent can use
pm_tools = [
    Tool(
        name="create_new_task",
        func=create_new_task_tool,
        description="Use this first to create a new task and get its ID.",
        args_schema=CreateTaskArgs
    ),
    Tool(
        name="assign_priority_to_task",
        func=assign_priority_to_task_tool,
        description="Use this to assign a priority to a task after it has been created.",
        args_schema=PriorityArgs
    ),
    Tool(
        name="assign_task_to_worker",
        func=assign_task_to_worker_tool,
        description="Use this to assign a task to a specific worker after it has been created.",
        args_schema=AssignWorkerArgs
    ),
    Tool(
        name="list_all_tasks",
        func=task_manager.list_all_tasks,
        description="Use this to list all current tasks and their status."
    ),
]
# --- 3. Project Manager Agent Definition ---
pm_prompt_template = ChatPromptTemplate.from_messages([
    ("system", """You are a focused Project Manager LLM agent. Your goal is to manage project tasks efficiently.
    
When you receive a new task request, follow these steps:
1.  First, create the task with the given description using the `create_new_task` tool. You must do this first to get a `task_id`.
2.  Next, analyze the user's request to see if a priority or an assignee is mentioned.
    - If a priority is mentioned (e.g., "urgent", "ASAP", "critical"), map it to P0. Use `assign_priority_to_task`.
    - If a worker is mentioned, use `assign_task_to_worker`.
3.  If any information (priority, assignee) is missing, you must make a reasonable default assignment (e.g., assign P1 priority and assign to 'Worker A').
4.  Once the task is fully processed, use `list_all_tasks` to show the final state.
    
Available workers: 'Worker A', 'Worker B', 'Review Team'
Priority levels: P0 (highest), P1 (medium), P2 (lowest)
"""),
    ("placeholder", "{chat_history}"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
]) # Create the agent executor
pm_agent = create_react_agent(llm, pm_tools, pm_prompt_template)
pm_agent_executor = AgentExecutor(
    agent=pm_agent,
    tools=pm_tools,
    verbose=True,
    handle_parsing_errors=True,
    memory=ConversationBufferMemory(memory_key="chat_history", return_messages=True)
)
# --- 4. Simple Interaction Flow ---
async def run_simulation():
    print("--- Project Manager Simulation ---")
    
    # Scenario 1: Handle a new, urgent feature request
    print("\n[User Request] I need a new login system implemented ASAP. It should be assigned to Worker B.")
    await pm_agent_executor.ainvoke({"input": "Create a task to implement a new login system. It's urgent and should be assigned to Worker B."})
    
    print("\n" + "-"*60 + "\n")
    
    # Scenario 2: Handle a less urgent content update with fewer details
    print("[User Request] We need to review the marketing website content.")
    await pm_agent_executor.ainvoke({"input": "Manage a new task: Review marketing website content."})
    
    print("\n--- Simulation Complete ---")

# Run the simulation
if __name__ == "__main__":
    asyncio.run(run_simulation())
```

Este código implementa un sistema de gestión de tareas simple usando Python y LangChain, diseñado para simular un agente gestor de proyectos impulsado por un modelo de lenguaje grande.

El sistema emplea una clase SuperSimpleTaskManager para gestionar eficientemente tareas dentro de memoria, utilizando una estructura de diccionario para recuperación de datos rápida. Cada tarea es representada por un modelo Pydantic Task, que abarca atributos como un identificador único, un texto descriptivo, un nivel de prioridad opcional (P0, P1, P2), y una designación de asignado opcional.El uso de memoria varía basado en tipo de tarea, el número de trabajadores, y otros factores contribuyentes. El gestor de tareas proporciona métodos para creación de tarea, modificación de tarea, y recuperación de todas las tareas. 

El agente interactúa con el gestor de tareas vía un conjunto definido de Herramientas. Estas herramientas facilitan la creación de nuevas tareas, la asignación de prioridades a tareas, la asignación de tareas a personal, y el listado de todas las tareas. Cada herramienta está encapsulada para habilitar interacción con una instancia del SuperSimpleTaskManager. Modelos Pydantic son utilizados para delinear los argumentos requisitos para las herramientas, asegurando así validación de datos. 

Un AgentExecutor es configurado con el modelo de lenguaje, el conjunto de herramientas, y un componente de memoria de conversación para mantener continuidad contextual. Un ChatPromptTemplate específico es definido para dirigir el comportamiento del agente en su rol de gestión de proyectos. El prompt instruye al agente a iniciar creando una tarea, subsecuentemente asignando prioridad y personal como especificado, y concluyendo con una lista de tareas comprehensiva. Asignaciones por defecto, como prioridad P1 y 'Trabajador A', están estipuladas dentro del prompt para instancias donde información está ausente. 

El código incorpora una función de simulación (run\_simulation) de naturaleza asíncrona para demostrar la capacidad operacional del agente. La simulación ejecuta dos escenarios distintos: la gestión de una tarea urgente con personal designado, y la gestión de una tarea menos urgente con entrada mínima. Las acciones del agente y procesos lógicos son enviados a la consola debido a la activación de verbose=True dentro del AgentExecutor.

# De un Vistazo

**Qué:** Agentes IA operando en entornos complejos enfrentan una multitud de acciones potenciales, objetivos en conflicto, y recursos finitos. Sin un método claro para determinar su próximo movimiento, estos agentes arriesgan volverse ineficientes e inefectivos. Esto puede llevar a retrasos operacionales significativos o un fallo completo para lograr objetivos primarios. El desafío central es gestionar este número abrumador de opciones para asegurar que el agente actúe con propósito y lógicamente.

**Por qué:** El patrón de Priorización proporciona una solución estandarizada para este problema habilitando a agentes a clasificar tareas y objetivos. Esto se logra estableciendo criterios claros como urgencia, importancia, dependencias, y costo de recursos. El agente entonces evalúa cada acción potencial contra estos criterios para determinar el curso de acción más crítico y oportuno. Esta capacidad agéntica permite al sistema adaptarse dinámicamente a circunstancias cambiantes y gestionar recursos restringidos efectivamente. Enfocándose en los ítems de más alta prioridad, el comportamiento del agente se vuelve más inteligente, robusto y alineado con sus objetivos estratégicos.

**Regla de oro:** Usar el patrón de Priorización cuando un sistema agéntico debe gestionar autónomamente múltiples tareas u objetivos, a menudo en conflicto bajo restricciones de recursos para operar efectivamente en un entorno dinámico.

**Resumen visual:**

**![][image1]**

Fig.1: Patrón de diseño de Priorización

# Puntos Clave

* Priorización habilita a agentes IA a funcionar efectivamente en entornos complejos y multifacéticos.  
* Agentes utilizan criterios establecidos como urgencia, importancia, y dependencias para evaluar y clasificar tareas.  
* Re-priorización dinámica permite a agentes ajustar su enfoque operacional en respuesta a cambios en tiempo real.   
* Priorización ocurre a varios niveles, abarcando objetivos estratégicos generales y decisiones tácticas inmediatas.   
* Priorización efectiva resulta en eficiencia incrementada y robustez operacional mejorada de agentes IA.

# Conclusiones

En conclusión, el patrón de priorización es una piedra angular de IA agéntica efectiva, equipando sistemas para navegar las complejidades de entornos dinámicos con propósito e inteligencia. Permite a un agente evaluar autónomamente una multitud de tareas y objetivos en conflicto, tomando decisiones razonadas sobre dónde enfocar sus recursos limitados. Esta capacidad agéntica va más allá de ejecución de tarea simple, habilitando al sistema a actuar como un tomador de decisiones estratégico y proactivo. Evaluando criterios como urgencia, importancia, y dependencias, el agente demuestra un proceso de razonamiento sofisticado similar al humano.

Una característica clave de este comportamiento agéntico es re-priorización dinámica, que otorga al agente la autonomía de adaptar su enfoque en tiempo real conforme las condiciones cambian. Como se demuestra en el ejemplo de código, el agente interpreta solicitudes ambiguas, selecciona y usa autónomamente las herramientas apropiadas, y secuencia lógicamente sus acciones para cumplir sus objetivos. Esta capacidad de auto-gestionar su flujo de trabajo es lo que separa un sistema agéntico verdadero de un script automatizado simple. Finalmente, dominar priorización es fundamental para crear agentes robustos e inteligentes que pueden operar efectiva y confiablemente en cualquier escenario complejo del mundo real.

# Referencias

1. Examining the Security of Artificial Intelligence in Project Management: A Case Study of AI-driven Project Scheduling and Resource Allocation in Information Systems Projects ; [https://www.irejournals.com/paper-details/1706160](https://www.irejournals.com/paper-details/1706160)   
2. AI-Driven Decision Support Systems in Agile Software Project Management: Enhancing Risk Mitigation and Resource Allocation; [https://www.mdpi.com/2079-8954/13/3/208](https://www.mdpi.com/2079-8954/13/3/208)  

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAnAAAAG4CAYAAADFQNrnAAA8rElEQVR4Xu3dCfwd46H/8V4SWRDBpdnE0iUVS1FLxCW1pogqF2mktqCh1qBaS2iVl0hJNDRqrQTXtd32WmKLm6AtCV5qy4ZESILYIyGJ5M7/fh+vZ/5znt+cfeaceeZ83q/X8/qdM+v5zTNn5ntme74RAAAAwCvfcDsAAAAg2whwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHAAAgGcIcAAAAJ4hwAEAAHiGAAcAAOAZAhwAAIBnCHAAAACeIcABAAB4hgAHAADgGQIcAACAZwhwAAAAniHAAQAAeIYABwAA4BkCHLwyd+7cYL/99nM7AwDQUghw8Mo3vvENU9Zee223FwAALYMA56H//d//Lfk+z2yA69ixo9sLQAtope1do7BM/USA89RNN90Uhpm8lErYYddYYw23Fxpo+fLlbeqPUrqcffbZ7mJElVavXh3867/+a5tlS0mmPP300+4iR4ZVttdEZrz55pvmi/Yv//Iv5u+cOXOCL7/80vuiQFAJ+3+rlKNflatWrQqmTZvm9kIdJk6cGNbB1KlTg5UrV1JKFK3bffr0qXi9RXF2GY4fP77NcqbUXlasWBEMGjTILNtf/vKX7mJHRrE18Yi+aPqCde7c2bxuRdFfizNmzHB7t7HpppuagmTcddddZtn/8Ic/dHuhjK+++iro0KFDsM4667i9UAEbgpGeww8/3CzjZcuWub2QQXwbPKIv1oABA1r2eoUdd9yxIMDpfdyysN0eeOCBcNiFCxc6Q6EWWpa9e/d2O6NCWje1DE8++WS3F8rQchs5cqTbGQnTWY7TTz/d7YwMIsB5omvXruaL1ap0Gip6+lSl1PK4+uqrC4Zv3759MHjwYHcwVOEvf/lLuMzjgnNW6Oi0jnZl1ZgxY8w6meVlmEVaZkif3WYi+6glT+gLNWHCBLdzy1CAjYY3W8aOHesOamjnaI92sLOsn5bfnnvumbkjR/pOfP/732+zXrhhX88OXLBggTt60+gzvf32225nlKBlhvTZ7wyyj1rywN///veSR5vy7p577mmzg46WUi655JLguOOOczujBlrWWbghZP78+eY0rq1/fTd222234M9//nPw2muvmWE+/vjj4IUXXgguu+wy0y867K9//WszTDNDvT7Htdde63ZGCeW+60hGJdtVZAO15IFTTjmlZb9QOhVmd7xucIvulItp5k46b7SsZ86c6XZuKD0+xta77siutH7tHclnnnlmOP63vvWtisdPmuavz4LKteo2sNHs9wPZRy154Oijj27JL9TixYtLBje3IF1axs0KcHpws+Y/evRot1dNdE3l+uuvb6a57777ur1Tp/kS4KrDd7wx2J76g1ryQCsGuPPPP79NQKuk6LRZs46q5J2Wb6MD3EMPPWTmqyCvU6fFPPfccwU3LlxxxRXm2VbWH/7wh2DJkiXhe0unXO2608hH82h+BLjqaJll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>