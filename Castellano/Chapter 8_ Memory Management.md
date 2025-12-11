# Capítulo 8: Gestión de Memoria 

Una gestión de memoria eficaz es crucial para que los agentes inteligentes conserven información. Los agentes requieren diferentes tipos de memoria, muy parecido a los humanos, para operar eficientemente. Este capítulo profundiza en la gestión de memoria, abordando específicamente los requisitos de memoria inmediata (corto plazo) y persistente (largo plazo) de los agentes.

En los sistemas de agentes, la memoria se refiere a la capacidad de un agente para retener y utilizar información de interacciones pasadas, observaciones y experiencias de aprendizaje. Esta capacidad permite a los agentes tomar decisiones informadas, mantener contexto conversacional y mejorar con el tiempo. La memoria del agente generalmente se categoriza en dos tipos principales:

* **Memoria a Corto Plazo (Memoria Contextual):** Similar a la memoria de trabajo, esta contiene información que se está procesando actualmente o que se ha accedido recientemente. Para agentes que usan modelos de lenguaje grandes (LLMs), la memoria a corto plazo existe principalmente dentro de la ventana de contexto. Esta ventana contiene mensajes recientes, respuestas del agente, resultados de uso de herramientas y reflexiones del agente de la interacción actual, todo lo cual informa las respuestas y acciones subsiguientes del LLM. La ventana de contexto tiene una capacidad limitada, restringiendo la cantidad de información reciente que un agente puede acceder directamente. La gestión eficiente de memoria a corto plazo involucra mantener la información más relevante dentro de este espacio limitado, posiblemente a través de técnicas como resumir segmentos de conversación más antiguos o enfatizar detalles clave. El advenimiento de modelos con ventanas de 'contexto largo' simplemente expande el tamaño de esta memoria a corto plazo, permitiendo que más información se mantenga dentro de una sola interacción. Sin embargo, este contexto sigue siendo efímero y se pierde una vez que la sesión concluye, y puede ser costoso e ineficiente de procesar cada vez. Consecuentemente, los agentes requieren tipos de memoria separados para lograr verdadera persistencia, recordar información de interacciones pasadas y construir una base de conocimiento duradera.  
* **Memoria a Largo Plazo (Memoria Persistente):** Esta actúa como un repositorio para información que los agentes necesitan retener a través de varias interacciones, tareas o períodos extendidos, similar a bases de conocimiento a largo plazo. Los datos típicamente se almacenan fuera del entorno de procesamiento inmediato del agente, a menudo en bases de datos, grafos de conocimiento o bases de datos vectoriales. En bases de datos vectoriales, la información se convierte en vectores numéricos y se almacena, permitiendo a los agentes recuperar datos basándose en similitud semántica en lugar de coincidencias exactas de palabras clave, un proceso conocido como búsqueda semántica. Cuando un agente necesita información de la memoria a largo plazo, consulta el almacenamiento externo, recupera datos relevantes y los integra en el contexto a corto plazo para uso inmediato, combinando así conocimiento previo con la interacción actual.

# Aplicaciones Prácticas y Casos de Uso

La gestión de memoria es vital para que los agentes rastreen información y operen inteligentemente a lo largo del tiempo. Esto es esencial para que los agentes superen las capacidades básicas de responder preguntas. Las aplicaciones incluyen:

* **Chatbots e IA Conversacional:** Mantener el flujo de conversación depende de la memoria a corto plazo. Los chatbots requieren recordar entradas previas del usuario para proporcionar respuestas coherentes. La memoria a largo plazo permite a los chatbots recordar preferencias del usuario, problemas pasados o discusiones previas, ofreciendo interacciones personalizadas y continuas.  
* **Agentes Orientados a Tareas:** Los agentes que gestionan tareas de múltiples pasos necesitan memoria a corto plazo para rastrear pasos previos, progreso actual y objetivos generales. Esta información podría residir en el contexto de la tarea o almacenamiento temporal. La memoria a largo plazo es crucial para acceder a datos específicos relacionados con el usuario que no están en el contexto inmediato.  
* **Experiencias Personalizadas:** Los agentes que ofrecen interacciones adaptadas utilizan memoria a largo plazo para almacenar y recuperar preferencias del usuario, comportamientos pasados e información personal. Esto permite a los agentes adaptar sus respuestas y sugerencias.  
* **Aprendizaje y Mejora:** Los agentes pueden refinar su rendimiento aprendiendo de interacciones pasadas. Estrategias exitosas, errores e información nueva se almacenan en memoria a largo plazo, facilitando adaptaciones futuras. Los agentes de aprendizaje por refuerzo almacenan estrategias aprendidas o conocimiento de esta manera.  
* **Recuperación de Información (RAG):** Los agentes diseñados para responder preguntas acceden a una base de conocimiento, su memoria a largo plazo, a menudo implementada dentro de Generación Aumentada por Recuperación (RAG). El agente recupera documentos o datos relevantes para informar sus respuestas.  
* **Sistemas Autónomos:** Robots o carros auto-dirigidos requieren memoria para mapas, rutas, ubicaciones de objetos y comportamientos aprendidos. Esto involucra memoria a corto plazo para alrededores inmediatos y memoria a largo plazo para conocimiento ambiental general.

La memoria permite a los agentes mantener historial, aprender, personalizar interacciones y gestionar problemas complejos y dependientes del tiempo.

# Código Práctico: Gestión de Memoria en Google Agent Developer Kit (ADK)

El Google Agent Developer Kit (ADK) ofrece un método estructurado para gestionar contexto y memoria, incluyendo componentes para aplicación práctica. Una comprensión sólida de Session, State y Memory del ADK es vital para construir agentes que necesitan retener información.

Igual que en las interacciones humanas, los agentes requieren la capacidad de recordar intercambios previos para conducir conversaciones coherentes y naturales. El ADK simplifica la gestión de contexto a través de tres conceptos centrales y sus servicios asociados.

Cada interacción con un agente puede considerarse un hilo de conversación único. Los agentes podrían necesitar acceder a datos de interacciones anteriores. El ADK estructura esto de la siguiente manera:

* **Session:** Un hilo de chat individual que registra mensajes y acciones (Events) para esa interacción específica, también almacenando datos temporales (State) relevantes a esa conversación.  
* **State (session.state):** Datos almacenados dentro de una Session, conteniendo información relevante solo al hilo de chat actual y activo.  
* **Memory:** Un repositorio de información buscable procedente de varios chats pasados o fuentes externas, sirviendo como recurso para recuperación de datos más allá de la conversación inmediata.

El ADK proporciona servicios dedicados para gestionar componentes críticos esenciales para construir agentes complejos, con estado y conscientes del contexto. El SessionService gestiona hilos de chat (objetos Session) manejando su iniciación, registro y terminación, mientras que el MemoryService supervisa el almacenamiento y recuperación de conocimiento a largo plazo (Memory).

Tanto el SessionService como el MemoryService ofrecen varias opciones de configuración, permitiendo a los usuarios elegir métodos de almacenamiento basados en las necesidades de la aplicación. Las opciones en memoria están disponibles para propósitos de prueba, aunque los datos no persistirán a través de reinicios. Para almacenamiento persistente y escalabilidad, el ADK también soporta servicios basados en base de datos y en la nube.

## Session: Manteniendo Registro de Cada Chat

Un objeto Session en ADK está diseñado para rastrear y gestionar hilos de chat individuales. Al iniciar una conversación con un agente, el SessionService genera un objeto Session, representado como \`google.adk.sessions.Session\`. Este objeto encapsula todos los datos relevantes a un hilo de conversación específico, incluyendo identificadores únicos (id, app\_name, user\_id), un registro cronológico de eventos como objetos Event, un área de almacenamiento para datos temporales específicos de la sesión conocidos como state, y una marca de tiempo indicando la última actualización (last\_update\_time). Los desarrolladores típicamente interactúan con objetos Session indirectamente a través del SessionService. El SessionService es responsable de gestionar el ciclo de vida de las sesiones de conversación, lo que incluye iniciar nuevas sesiones, reanudar sesiones previas, registrar actividad de sesión (incluyendo actualizaciones de state), identificar sesiones activas y gestionar la eliminación de datos de sesión. El ADK proporciona varias implementaciones de SessionService con diferentes mecanismos de almacenamiento para historial de sesión y datos temporales, como el InMemorySessionService, que es adecuado para pruebas pero no proporciona persistencia de datos a través de reinicios de aplicación.

```python
# Example: Using InMemorySessionService
# This is suitable for local development and testing where data  
# persistence across application restarts is not required.
from google.adk.sessions import InMemorySessionService

session_service = InMemorySessionService()
```

Luego está DatabaseSessionService si quieres guardado confiable en una base de datos que gestiones. 

```python
# Example: Using DatabaseSessionService
# This is suitable for production or development requiring persistent storage.
# You need to configure a database URL (e.g., for SQLite, PostgreSQL, etc.).
# Requires: pip install google-adk[sqlalchemy] and a database driver (e.g., psycopg2 for PostgreSQL)
from google.adk.sessions import DatabaseSessionService

# Example using a local SQLite file:
db_url = "sqlite:///./my_agent_data.db"
session_service = DatabaseSessionService(db_url=db_url)
```

Además, está VertexAiSessionService que usa infraestructura de Vertex AI para producción escalable en Google Cloud.

```python
# Example: Using VertexAiSessionService
# This is suitable for scalable production on Google Cloud Platform, leveraging
# Vertex AI infrastructure for session management.
# Requires: pip install google-adk[vertexai] and GCP setup/authentication
from google.adk.sessions import VertexAiSessionService

PROJECT_ID = "your-gcp-project-id"  # Replace with your GCP project ID
LOCATION = "us-central1"  # Replace with your desired GCP location

# The app_name used with this service should correspond to the Reasoning Engine ID or name
REASONING_ENGINE_APP_NAME = "projects/your-gcp-project-id/locations/us-central1/reasoningEngines/your-engine-id"  # Replace with your Reasoning Engine resource name

session_service = VertexAiSessionService(project=PROJECT_ID, location=LOCATION)

# When using this service, pass REASONING_ENGINE_APP_NAME to service methods:
# session_service.create_session(app_name=REASONING_ENGINE_APP_NAME, ...)
# session_service.get_session(app_name=REASONING_ENGINE_APP_NAME, ...)
# session_service.append_event(session, event, app_name=REASONING_ENGINE_APP_NAME)
# session_service.delete_session(app_name=REASONING_ENGINE_APP_NAME, ...)
```

Elegir un SessionService apropiado es crucial ya que determina cómo se almacenan el historial de interacciones del agente y los datos temporales y su persistencia.

Cada intercambio de mensajes involucra un proceso cíclico: Se recibe un mensaje, el Runner recupera o establece una Session usando el SessionService, el agente procesa el mensaje usando el contexto de la Session (state e interacciones históricas), el agente genera una respuesta y puede actualizar el state, el Runner encapsula esto como un Event, y el método session\_service.append\_event registra el nuevo evento y actualiza el state en almacenamiento. La Session luego espera el siguiente mensaje. Idealmente, el método delete\_session se emplea para terminar la sesión cuando concluye la interacción. Este proceso ilustra cómo el SessionService mantiene continuidad gestionando el historial específico de la Session y datos temporales.

## State: The Session's Scratchpad

In the ADK, each Session, representing a chat thread, includes a state component akin to an agent's temporary working memory for the duration of that specific conversation. While session.events logs the entire chat history, session.state stores and updates dynamic data points relevant to the active chat.

Fundamentally, session.state operates as a dictionary, storing data as key-value pairs. Its core function is to enable the agent to retain and manage details essential for coherent dialogue, such as user preferences, task progress, incremental data collection, or conditional flags influencing subsequent agent actions.

The state’s structure comprises string keys paired with values of serializable Python types, including strings, numbers, booleans, lists, and dictionaries containing these basic types. State is dynamic, evolving throughout the conversation. The permanence of these changes depends on the configured SessionService.

State organization can be achieved using key prefixes to define data scope and persistence. Keys without prefixes are session-specific. 

* The user: prefix associates data with a user ID across all sessions.   
* The app: prefix designates data shared among all users of the application.   
* The temp: prefix indicates data valid only for the current processing turn and is not persistently stored. 

The agent accesses all state data through a single session.state dictionary. The SessionService handles data retrieval, merging, and persistence. State should be updated upon adding an Event to the session history via session\_service.append\_event(). This ensures accurate tracking, proper saving in persistent services, and safe handling of state changes.

## State: La Libreta de Apuntes de la Session

En el ADK, cada Session, representando un hilo de chat, incluye un componente state similar a la memoria de trabajo temporal de un agente para la duración de esa conversación específica. Mientras que session.events registra el historial completo del chat, session.state almacena y actualiza puntos de datos dinámicos relevantes al chat activo.

Fundamentalmente, session.state opera como un diccionario, almacenando datos como pares clave-valor. Su función central es permitir al agente retener y gestionar detalles esenciales para diálogo coherente, como preferencias del usuario, progreso de tareas, recolección de datos incremental, o banderas condicionales que influyen acciones subsiguientes del agente.

La estructura del state comprende claves string emparejadas con valores de tipos Python serializables, incluyendo strings, números, booleanos, listas y diccionarios conteniendo estos tipos básicos. State es dinámico, evolucionando a lo largo de la conversación. La permanencia de estos cambios depende del SessionService configurado.

La organización del state puede lograrse usando prefijos de clave para definir alcance de datos y persistencia. Las claves sin prefijos son específicas de la sesión.

* El prefijo user: asocia datos con un ID de usuario a través de todas las sesiones.   
* El prefijo app: designa datos compartidos entre todos los usuarios de la aplicación.   
* El prefijo temp: indica datos válidos solo para el turno de procesamiento actual y no se almacenan persistentemente. 

El agente accede a todos los datos de state a través de un solo diccionario session.state. El SessionService maneja recuperación de datos, fusión y persistencia. State debe actualizarse al agregar un Event al historial de sesión vía session\_service.append\_event(). Esto asegura rastreo preciso, guardado apropiado en servicios persistentes y manejo seguro de cambios de state.

1. **La Manera Simple: Usar output\_key (para Respuestas de Texto del Agente):** Esta es la manera más fácil si solo quieres guardar la respuesta de texto final de tu agente directamente en el state. Cuando configures tu LlmAgent, solo dile el output\_key que quieres usar. El Runner ve esto y automáticamente crea las acciones necesarias para guardar la respuesta al state cuando añade el evento. Veamos un ejemplo de código demostrando actualización de state vía output\_key.

| `# Import necessary classes from the Google Agent Developer Kit (ADK) from google.adk.agents import LlmAgent from google.adk.sessions import InMemorySessionService, Session from google.adk.runners import Runner from google.genai.types import Content, Part # Define an LlmAgent with an output_key. greeting_agent = LlmAgent(    name="Greeter",    model="gemini-2.0-flash",    instruction="Generate a short, friendly greeting.",    output_key="last_greeting" ) # --- Setup Runner and Session --- app_name, user_id, session_id = "state_app", "user1", "session1" session_service = InMemorySessionService() runner = Runner(    agent=greeting_agent,    app_name=app_name,    session_service=session_service ) session = session_service.create_session(    app_name=app_name,    user_id=user_id,    session_id=session_id ) print(f"Initial state: {session.state}") # --- Run the Agent --- user_message = Content(parts=[Part(text="Hello")]) print("\n--- Running the agent ---") for event in runner.run(    user_id=user_id,    session_id=session_id,    new_message=user_message ):    if event.is_final_response():      print("Agent responded.") # --- Check Updated State --- # Correctly check the state *after* the runner has finished processing all events. updated_session = session_service.get_session(app_name, user_id, session_id) print(f"\nState after agent run: {updated_session.state}")` |
| :---- |

Behind the scenes, the Runner sees your output\_key and automatically creates the necessary actions with a state\_delta when it calls append\_event.

2. **The Standard Way: Using EventActions.state\_delta (for More Complicated Updates):** For times when you need to do more complex things – like updating several keys at once, saving things that aren't just text, targeting specific scopes like user: or app:, or making updates that aren't tied to the agent's final text reply – you'll manually build a dictionary of your state changes (the state\_delta) and include it within the EventActions of the Event you're appending. Let's look at one example:

| ``import time from google.adk.tools.tool_context import ToolContext from google.adk.sessions import InMemorySessionService # --- Define the Recommended Tool-Based Approach --- def log_user_login(tool_context: ToolContext) -> dict:    """    Updates the session state upon a user login event.    This tool encapsulates all state changes related to a user login.    Args:        tool_context: Automatically provided by ADK, gives access to session state.    Returns:        A dictionary confirming the action was successful.    """    # Access the state directly through the provided context.    state = tool_context.state       # Get current values or defaults, then update the state.    # This is much cleaner and co-locates the logic.    login_count = state.get("user:login_count", 0) + 1    state["user:login_count"] = login_count    state["task_status"] = "active"    state["user:last_login_ts"] = time.time()    state["temp:validation_needed"] = True       print("State updated from within the `log_user_login` tool.")       return {        "status": "success",        "message": f"User login tracked. Total logins: {login_count}."    } # --- Demonstration of Usage --- # In a real application, an LLM Agent would decide to call this tool. # Here, we simulate a direct call for demonstration purposes. # 1. Setup session_service = InMemorySessionService() app_name, user_id, session_id = "state_app_tool", "user3", "session3" session = session_service.create_session(    app_name=app_name,    user_id=user_id,    session_id=session_id,    state={"user:login_count": 0, "task_status": "idle"} ) print(f"Initial state: {session.state}") # 2. Simulate a tool call (in a real app, the ADK Runner does this) # We create a ToolContext manually just for this standalone example. from google.adk.tools.tool_context import InvocationContext mock_context = ToolContext(    invocation_context=InvocationContext(        app_name=app_name, user_id=user_id, session_id=session_id,        session=session, session_service=session_service    ) ) # 3. Execute the tool log_user_login(mock_context) # 4. Check the updated state updated_session = session_service.get_session(app_name, user_id, session_id) print(f"State after tool execution: {updated_session.state}") # Expected output will show the same state change as the  # "Before" case, # but the code organization is significantly cleaner  # and more robust.`` |
| :---- |

This code demonstrates a tool-based approach for managing user session state in an application. It defines a function *log\_user\_login*, which acts as a tool. This tool is responsible for updating the session state when a user logs in.  
The function takes a ToolContext object, provided by the ADK, to access and modify the session's state dictionary. Inside the tool, it increments a *user:login\_count*, sets the t*ask\_status* to "active", records the *user:last\_login\_ts (timestamp)*, and adds a temporary flag temp:validation\_needed. 

The demonstration part of the code simulates how this tool would be used. It sets up an in-memory session service and creates an initial session with some predefined state. A ToolContext is then manually created to mimic the environment in which the ADK Runner would execute the tool. The log\_user\_login function is called with this mock context. Finally, the code retrieves the session again to show that the state has been updated by the tool's execution. The goal is to show how encapsulating state changes within tools makes the code cleaner and more organized compared to directly manipulating state outside of tools.

Note that direct modification of the \`session.state\` dictionary after retrieving a session is strongly discouraged as it bypasses the standard event processing mechanism. Such direct changes will not be recorded in the session's event history, may not be persisted by the selected \`SessionService\`, could lead to concurrency issues, and will not update essential metadata such as timestamps. The recommended methods for updating the session state are using the \`output\_key\` parameter on an \`LlmAgent\` (specifically for the agent's final text responses) or including state changes within \`EventActions.state\_delta\` when appending an event via \`session\_service.append\_event()\`. The \`session.state\` should primarily be used for reading existing data.

To recap, when designing your state, keep it simple, use basic data types, give your keys clear names and use prefixes correctly, avoid deep nesting, and always update state using the append\_event process.

## Memory: Long-Term Knowledge with MemoryService

In agent systems, the Session component maintains a record of the current chat history (events) and temporary data (state) specific to a single conversation. However, for agents to retain information across multiple interactions or access external data, long-term knowledge management is necessary. This is facilitated by the MemoryService.

```python
# Example: Using InMemoryMemoryService
# This is suitable for local development and testing where data  
# persistence across application restarts is not required.  
# Memory content is lost when the app stops.
from google.adk.memory import InMemoryMemoryService

memory_service = InMemoryMemoryService()
```

Session y State pueden conceptualizarse como memoria a corto plazo para una sola sesión de chat, mientras que el Conocimiento a Largo Plazo gestionado por el MemoryService funciona como un repositorio persistente y buscable. Este repositorio puede contener información de múltiples interacciones pasadas o fuentes externas. El MemoryService, tal como se define por la interfaz BaseMemoryService, establece un estándar para gestionar este conocimiento a largo plazo y buscable. Sus funciones principales incluyen agregar información, que involucra extraer contenido de una sesión y almacenarlo usando el método add\_session\_to\_memory, y recuperar información, que permite a un agente consultar el almacén y recibir datos relevantes usando el método search\_memory.

El ADK ofrece varias implementaciones para crear este almacén de conocimiento a largo plazo. El InMemoryMemoryService proporciona una solución de almacenamiento temporal adecuada para propósitos de prueba, pero los datos no se preservan a través de reinicios de aplicación. Para entornos de producción, típicamente se utiliza el VertexAiRagMemoryService. Este servicio aprovecha el servicio de Generación Aumentada por Recuperación (RAG) de Google Cloud, habilitando capacidades de búsqueda escalables, persistentes y semánticas (También, refiere al capítulo 14 sobre RAG).

```python
# Example: Using VertexAiRagMemoryService
# This is suitable for scalable production on GCP, leveraging
# Vertex AI RAG (Retrieval Augmented Generation) for persistent,  
# searchable memory.
# Requires: pip install google-adk[vertexai], GCP  
# setup/authentication, and a Vertex AI RAG Corpus.
from google.adk.memory import VertexAiRagMemoryService

# The resource name of your Vertex AI RAG Corpus
RAG_CORPUS_RESOURCE_NAME = "projects/your-gcp-project-id/locations/us-central1/ragCorpora/your-corpus-id"  # Replace with your Corpus resource name

# Optional configuration for retrieval behavior
SIMILARITY_TOP_K = 5  # Number of top results to retrieve
VECTOR_DISTANCE_THRESHOLD = 0.7  # Threshold for vector similarity

memory_service = VertexAiRagMemoryService(
    rag_corpus=RAG_CORPUS_RESOURCE_NAME,
    similarity_top_k=SIMILARITY_TOP_K,
    vector_distance_threshold=VECTOR_DISTANCE_THRESHOLD
)

# When using this service, methods like add_session_to_memory  
# and search_memory will interact with the specified Vertex AI  
# RAG Corpus.
```

# Código práctico: Gestión de Memoria en LangChain y LangGraph

En LangChain y LangGraph, la Memoria es un componente crítico para crear aplicaciones conversacionales inteligentes y de sensación natural. Permite a un agente de IA recordar información de interacciones pasadas, aprender de retroalimentación y adaptarse a preferencias del usuario. La característica de memoria de LangChain proporciona la base para esto al referenciar un historial almacenado para enriquecer prompts actuales y luego registrar el último intercambio para uso futuro. Mientras los agentes manejan tareas más complejas, esta capacidad se vuelve esencial tanto para eficiencia como para satisfacción del usuario.

**Memoria a Corto Plazo:** Esta está limitada por hilo, significando que rastrea la conversación en curso dentro de una sola sesión o hilo. Proporciona contexto inmediato, pero un historial completo puede desafiar la ventana de contexto de un LLM, potencialmente llevando a errores o rendimiento pobre. LangGraph gestiona memoria a corto plazo como parte del estado del agente, que se persiste vía un checkpointer, permitiendo que un hilo se reanude en cualquier momento.

**Memoria a Largo Plazo:** Esta almacena datos específicos del usuario o a nivel de aplicación a través de sesiones y se comparte entre hilos conversacionales. Se guarda en "namespaces" personalizados y puede recordarse en cualquier momento en cualquier hilo. LangGraph proporciona almacenes para guardar y recordar memorias a largo plazo, habilitando a los agentes retener conocimiento indefinidamente.

LangChain proporciona varias herramientas para gestionar historial de conversación, desde control manual hasta integración automatizada dentro de cadenas.

**ChatMessageHistory: Gestión Manual de Memoria.** Para control directo y simple sobre el historial de una conversación fuera de una cadena formal, la clase ChatMessageHistory es ideal. Permite el rastreo manual de intercambios de diálogo.

```python
from langchain.memory import ChatMessageHistory

# Initialize the history object
history = ChatMessageHistory()

# Add user and AI messages
history.add_user_message("I'm heading to New York next week.")
history.add_ai_message("Great! It's a fantastic city.")

# Access the list of messages
print(history.messages)
```

**ConversationBufferMemory: Memoria Automatizada para Cadenas**. Para integrar memoria directamente en cadenas, ConversationBufferMemory es una opción común. Mantiene un buffer de la conversación y lo hace disponible a tu prompt. Su comportamiento puede personalizarse con dos parámetros clave:

* memory\_key: Un string que especifica el nombre de variable en tu prompt que contendrá el historial del chat. Por defecto es "history".  
* return\_messages: Un booleano que dicta el formato del historial.  
  * Si es False (por defecto), devuelve un string formateado único, que es ideal para LLMs estándar.  
  * Si es True, devuelve una lista de objetos de mensaje, que es el formato recomendado para Modelos de Chat.

```python
from langchain.memory import ConversationBufferMemory

# Initialize memory
memory = ConversationBufferMemory()

# Save a conversation turn
memory.save_context({"input": "What's the weather like?"}, {"output": "It's sunny today."})

# Load the memory as a string
print(memory.load_memory_variables({}))
```

Integrar esta memoria en una LLMChain permite al modelo acceder al historial de la conversación y proporcionar respuestas contextualmente relevantes

```python
from langchain_openai import OpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

# 1. Define LLM and Prompt
llm = OpenAI(temperature=0)
template = """You are a helpful travel agent.
Previous conversation:
{history}
New question: {question}
Response:"""
prompt = PromptTemplate.from_template(template)

# 2. Configure Memory
# The memory_key "history" matches the variable in the prompt
memory = ConversationBufferMemory(memory_key="history")

# 3. Build the Chain
conversation = LLMChain(llm=llm, prompt=prompt, memory=memory)

# 4. Run the Conversation
response = conversation.predict(question="I want to book a flight.")
print(response)
response = conversation.predict(question="My name is Sam, by the way.")
print(response)
response = conversation.predict(question="What was my name again?")
print(response)
```

Para efectividad mejorada con modelos de chat, se recomienda usar una lista estructurada de objetos de mensaje estableciendo \`return\_messages=True\`.

```python
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)

# 1. Define Chat Model and Prompt
llm = ChatOpenAI()
prompt = ChatPromptTemplate(
    messages=[
        SystemMessagePromptTemplate.from_template("You are a friendly assistant."),
        MessagesPlaceholder(variable_name="chat_history"),
        HumanMessagePromptTemplate.from_template("{question}")
    ]
)

# 2. Configure Memory
# return_messages=True is essential for chat models
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# 3. Build the Chain
conversation = LLMChain(llm=llm, prompt=prompt, memory=memory)

# 4. Run the Conversation
response = conversation.predict(question="Hi, I'm Jane.")
print(response)
response = conversation.predict(question="Do you remember my name?")
print(response)
```

**Tipos de Memoria a Largo Plazo**: La memoria a largo plazo permite a los sistemas retener información a través de diferentes conversaciones, proporcionando un nivel más profundo de contexto y personalización. Puede descomponerse en tres tipos análogos a la memoria humana:

* **Memoria Semántica: Recordar Hechos:** Esto involucra retener hechos específicos y conceptos, como preferencias del usuario o conocimiento del dominio. Se usa para fundamentar las respuestas de un agente, llevando a interacciones más personalizadas y relevantes. Esta información puede gestionarse como un "perfil" de usuario continuamente actualizado (un documento JSON) o como una "colección" de documentos factuales individuales.  
* **Memoria Episódica: Recordar Experiencias:** Esto involucra recordar eventos pasados o acciones. Para agentes de IA, la memoria episódica a menudo se usa para recordar cómo realizar una tarea. En la práctica, frecuentemente se implementa a través de prompting de ejemplos de pocos disparos, donde un agente aprende de secuencias de interacción exitosas pasadas para realizar tareas correctamente.  
* **Memoria Procedimental: Recordar Reglas:** Esta es la memoria de cómo realizar tareas—las instrucciones centrales y comportamientos del agente, a menudo contenidas en su prompt del sistema. Es común que los agentes modifiquen sus propios prompts para adaptarse y mejorar. Una técnica efectiva es "Reflexión," donde se da prompt a un agente con sus instrucciones actuales e interacciones recientes, luego se le pide refinar sus propias instrucciones.

A continuación se muestra pseudo-código demostrando cómo un agente podría usar reflexión para actualizar su memoria procedimental almacenada en un BaseStore de LangGraph

```python
# Node that updates the agent's instructions
def update_instructions(state: State, store: BaseStore):
    namespace = ("instructions",)
    # Get the current instructions from the store
    current_instructions = store.search(namespace)[0]
    
    # Create a prompt to ask the LLM to reflect on the conversation
    # and generate new, improved instructions
    prompt = prompt_template.format(
        instructions=current_instructions.value["instructions"],
        conversation=state["messages"]
    )
    
    # Get the new instructions from the LLM
    output = llm.invoke(prompt)
    new_instructions = output['new_instructions']
    
    # Save the updated instructions back to the store
    store.put(("agent_instructions",), "agent_a", {"instructions": new_instructions})

# Node that uses the instructions to generate a response
def call_model(state: State, store: BaseStore):
    namespace = ("agent_instructions", )
    # Retrieve the latest instructions from the store
    instructions = store.get(namespace, key="agent_a")[0]
    
    # Use the retrieved instructions to format the prompt
    prompt = prompt_template.format(instructions=instructions.value["instructions"])
    # ... application logic continues
```

LangGraph almacena memorias a largo plazo como documentos JSON en un almacén. Cada memoria se organiza bajo un namespace personalizado (como una carpeta) y una clave distinta (como un nombre de archivo). Esta estructura jerárquica permite organización y recuperación fácil de información. El siguiente código demuestra cómo usar InMemoryStore para poner, obtener y buscar memorias.

```python
from langgraph.store.memory import InMemoryStore

# A placeholder for a real embedding function
def embed(texts: list[str]) -> list[list[float]]:
    # In a real application, use a proper embedding model
    return [[1.0, 2.0] for _ in texts]

# Initialize an in-memory store. For production, use a database-backed store.
store = InMemoryStore(index={"embed": embed, "dims": 2})

# Define a namespace for a specific user and application context
user_id = "my-user"
application_context = "chitchat"
namespace = (user_id, application_context)

# 1. Put a memory into the store
store.put(
    namespace,
    "a-memory",  # The key for this memory
    {
        "rules": [
            "User likes short, direct language",
            "User only speaks English & python",
        ],
        "my-key": "my-value",
    },
)

# 2. Get the memory by its namespace and key
item = store.get(namespace, "a-memory")
print("Retrieved Item:", item)

# 3. Search for memories within the namespace, filtering by content
# and sorting by vector similarity to the query.
items = store.search(
    namespace,
    filter={"my-key": "my-value"},
    query="language preferences"
)
print("Search Results:", items)
```
| :---- |

# Vertex Memory Bank

Memory Bank, un servicio gestionado en el Vertex AI Agent Engine, proporciona a los agentes memoria persistente a largo plazo. El servicio usa modelos Gemini para analizar asincrónicamente historiales de conversación para extraer hechos clave y preferencias del usuario.

Esta información se almacena persistentemente, organizada por un alcance definido como ID de usuario, y se actualiza inteligentemente para consolidar nuevos datos y resolver contradicciones. Al iniciar una nueva sesión, el agente recupera memorias relevantes a través de un recuerdo completo de datos o una búsqueda de similitud usando embeddings. Este proceso permite a un agente mantener continuidad a través de sesiones y personalizar respuestas basándose en información recordada.

El runner del agente interactúa con el VertexAiMemoryBankService, que se inicializa primero. Este servicio maneja el almacenamiento automático de memorias generadas durante las conversaciones del agente. Cada memoria se etiqueta con un USER\_ID y APP\_NAME únicos, asegurando recuperación precisa en el futuro.

```python
from google.adk.memory import VertexAiMemoryBankService

agent_engine_id = agent_engine.api_resource.name.split("/")[-1]
memory_service = VertexAiMemoryBankService(
    project="PROJECT_ID",
    location="LOCATION",
    agent_engine_id=agent_engine_id
)

session = await session_service.get_session(
    app_name=app_name,
    user_id="USER_ID",
    session_id=session.id
)

await memory_service.add_session_to_memory(session)
```

Memory Bank ofrece integración perfecta con el Google ADK, proporcionando una experiencia inmediata lista para usar. Para usuarios de otros frameworks de agentes, como LangGraph y CrewAI, Memory Bank también ofrece soporte a través de llamadas API directas. Ejemplos de código en línea demostrando estas integraciones están fácilmente disponibles para lectores interesados.

# De un Vistazo

**Qué**: Los sistemas agénticos necesitan recordar información de interacciones pasadas para realizar tareas complejas y proporcionar experiencias coherentes. Sin un mecanismo de memoria, los agentes son sin estado, incapaces de mantener el contexto conversacional, aprender de la experiencia o personalizar respuestas para los usuarios. Esto los limita fundamentalmente a interacciones simples de una sola vez, fallando en manejar procesos de múltiples pasos o necesidades de usuario evolutivas. El problema central es cómo gestionar efectivamente tanto la información inmediata y temporal de una sola conversación como el vasto conocimiento persistente recopilado a lo largo del tiempo.

**Por qué:** La solución estandarizada es implementar un sistema de memoria de doble componente que distingue entre almacenamiento a corto y largo plazo. La memoria contextual a corto plazo mantiene datos de interacción reciente dentro de la ventana de contexto del LLM para mantener el flujo conversacional. Para información que debe persistir, las soluciones de memoria a largo plazo usan bases de datos externas, a menudo almacenes vectoriales, para recuperación eficiente y semántica. Los frameworks agénticos como el Google ADK proporcionan componentes específicos para gestionar esto, como Session para el hilo de conversación y State para sus datos temporales. Un MemoryService dedicado se usa para interfaz con la base de conocimiento a largo plazo, permitiendo al agente recuperar e incorporar información pasada relevante en su contexto actual.

**Regla general:** Usa este patrón cuando un agente necesite hacer más que responder una sola pregunta. Es esencial para agentes que deben mantener contexto a lo largo de una conversación, rastrear progreso en tareas de múltiples pasos, o personalizar interacciones recordando preferencias e historial del usuario. Implementa gestión de memoria cuando se espere que el agente aprenda o se adapte basándose en éxitos, fallos o información recientemente adquirida del pasado.

**Resumen visual**

**![][image1]**

Fig.1: Patrón de diseño de gestión de memoria

# Puntos Clave

Para recapitular rápidamente los puntos principales sobre gestión de memoria:

* La memoria es súper importante para que los agentes hagan seguimiento de las cosas, aprendan y personalicen las interacciones.
* La IA conversacional depende tanto de memoria a corto plazo para contexto inmediato dentro de una sola conversación como de memoria a largo plazo para conocimiento persistente a través de múltiples sesiones.
* La memoria a corto plazo (las cosas inmediatas) es temporal, a menudo limitada por la ventana de contexto del LLM o cómo el framework pasa el contexto.
* La memoria a largo plazo (las cosas que permanecen) guarda información a través de diferentes conversaciones usando almacenamiento externo como bases de datos vectoriales y se accede mediante búsqueda.
* Los frameworks como ADK tienen partes específicas como Session (el hilo de conversación), State (datos temporales de conversación), y MemoryService (el conocimiento a largo plazo buscable) para gestionar la memoria.
* El SessionService de ADK maneja toda la vida de una sesión de conversación, incluyendo su historial (eventos) y datos temporales (estado).
* El session.state de ADK es un diccionario para datos temporales de conversación. Los prefijos (user:, app:, temp:) te dicen dónde pertenecen los datos y si permanecen.
* En ADK, debes actualizar el estado usando EventActions.state_delta o output_key al agregar eventos, no cambiando el diccionario de estado directamente.
* El MemoryService de ADK es para poner información en almacenamiento a largo plazo y dejar que los agentes la busquen, a menudo usando herramientas.
* LangChain ofrece herramientas prácticas como ConversationBufferMemory para inyectar automáticamente el historial de una sola conversación en un prompt, permitiendo a un agente recordar el contexto inmediato.
* LangGraph habilita memoria avanzada a largo plazo usando un almacén para guardar y recuperar hechos semánticos, experiencias episódicas, o incluso reglas procedimentales actualizables a través de diferentes sesiones de usuario.
* Memory Bank es un servicio gestionado que proporciona a los agentes memoria persistente a largo plazo extrayendo, almacenando y recordando automáticamente información específica del usuario para habilitar conversaciones personalizadas y continuas a través de frameworks como Google ADK, LangGraph y CrewAI.

# Conclusión

Este capítulo profundizó en el trabajo realmente importante de la gestión de memoria para sistemas de agentes, mostrando la diferencia entre el contexto de corta duración y el conocimiento que persiste durante mucho tiempo. Hablamos sobre cómo estos tipos de memoria están configurados y dónde los ves usados en la construcción de agentes más inteligentes que pueden recordar cosas. Echamos un vistazo detallado a cómo Google ADK te proporciona piezas específicas como Session, State y MemoryService para manejar esto. Ahora que hemos cubierto cómo los agentes pueden recordar cosas, tanto a corto como a largo plazo, podemos pasar a cómo pueden aprender y adaptarse. El siguiente patrón "Aprendizaje y Adaptación" es sobre un agente cambiando cómo piensa, actúa o lo que sabe, todo basado en nuevas experiencias o datos. 

# Referencias

1. ADK Memory, [https://google.github.io/adk-docs/sessions/memory/](https://google.github.io/adk-docs/sessions/memory/)
2. LangGraph Memory, [https://langchain-ai.github.io/langgraph/concepts/memory/](https://langchain-ai.github.io/langgraph/concepts/memory/)
3. Vertex AI Agent Engine Memory Bank, [https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-memory-bank-in-public-preview](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-memory-bank-in-public-preview)   
   

[image1]: <data:image/png;base64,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f2C8io6p6xS9HwGuMX459YLjjjvOfZbFixfHw3yblZR8rrbtO9/5TrT99tsnxvjv8b1Ju+22W83pZIEAlw8sQQN6qeFqJzVwCgj+IPTwQPR6xb9Gx0Qhe5rHnQpwWhd0kWAtT3Vo9eiz/fKXvyx5/vOf/zx+rumo003y/yzoeLhO/8b0XgS4xnR6GVXzmc98xn0Ohf8kbckNP1/yebUAF75G63sY6sJxWkWAyweWoAG90nBlaeHChe4A84suuigaPXq0+36NBrY0RVtutKtMlxV5+OGHw4+BBmh+diLAqaPTMtP6kPaSEfpstQKcnocBLnTGGWe48TpxtrfehwDXGP+b7iad0a7P8PLLL4dVdQOcpA1w4bDweasIcPnAEjTAN1x5KH6rRzhcJcsAF04r+RzN0bzrRIDTWcN6ryuvvDKsqkrjtxrgRHdK6MQ6ovcgwDWm279f//66dVel420JcOg0lqABvuHQMT6WS/JG3mHA6mRBczTv2h3g1DFq3TjooIMqdpKVhok+WzMBLpyenmvccBdW1vQeBLjGdPP3+7nPfc69d60twgQ4dBpL0IBuNlztooN///SnP0W3336766z9d8yyqBPWFpXzzjsveuihh9z7hR020tM8bXeAe+c73xltsMEG4eCYlt8+++xTtqybLaeeemr4FtGLL77o6g4++OCwKjOaPgGuMX6ZdZq/JV/yhIVKCHDoNJagAd1quLrB33Wi2aLQ9va3vz2cLDKg+duuAKdg9s1vftO9Ry3rrrtu3XHSev755920Kl3UV8fB+fdpR+jXtAlwjfG/8U7y75k8o7kaAhw6jSVoQDcarm7THRT8905bFN6Su2lDviPWMSxonOZxuwKcaPr1zjjVOF/84hfj59papl2ljZRkINONve+88874edLw4cPdLYfaQd+jiAFuo402iq644opwcCr+d94p/lIhOmEhTYgnwKHTWIIGdLrh6hXa5em/e5qSxv333596XJTSfGtXgLv22mvd9HWsZC0a54ILLnCPt9lmm7J1IG3R91CnrACna8hVojs/aNx20HSLFuA0v//+97/Hy2CXXXZxw5LhqFZQ8q/rBO021T+Elc42rUb3ttXhGkk6JMDTd9PW3t/+9reJMaLoLW95S8nzJ554Ijr22GNLhmX9vQlw+cASNKCTDVevefDBB8s630rFq9UBqG7GjBmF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>