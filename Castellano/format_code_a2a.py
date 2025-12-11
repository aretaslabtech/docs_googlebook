import re

# Read the file
with open('Chapter 15_ Inter-Agent Communication (A2A).md', 'r', encoding='utf-8') as f:
    content = f.read()

# The old code block in table format
old_code = r'''| `def main\(host: str, port: int\):    # Verify an API key is set\.    # Not required if using Vertex AI APIs\.    if os\.getenv\('GOOGLE_GENAI_USE_VERTEXAI'\) != 'TRUE' and not os\.getenv\(        'GOOGLE_API_KEY'    \):        raise ValueError\(            'GOOGLE_API_KEY environment variable not set and '            'GOOGLE_GENAI_USE_VERTEXAI is not TRUE\.'        \)    skill = AgentSkill\(        id='check_availability',        name='Check Availability',        description="Checks a user's availability for a time using their Google Calendar",        tags=\['calendar'\],        examples=\['Am I free from 10am to 11am tomorrow\?'\],    \)    agent_card = AgentCard\(        name='Calendar Agent',        description="An agent that can manage a user's calendar",        url=f'http://\{host\}:\{port\}/',        version='1\.0\.0',        defaultInputModes=\['text'\],        defaultOutputModes=\['text'\],        capabilities=AgentCapabilities\(streaming=True\),        skills=\[skill\],    \)    adk_agent = asyncio\.run\(create_agent\(        client_id=os\.getenv\('GOOGLE_CLIENT_ID'\),        client_secret=os\.getenv\('GOOGLE_CLIENT_SECRET'\),    \)\)    runner = Runner\(        app_name=agent_card\.name,        agent=adk_agent,        artifact_service=InMemoryArtifactService\(\),        session_service=InMemorySessionService\(\),        memory_service=InMemoryMemoryService\(\),    \)    agent_executor = ADKAgentExecutor\(runner, agent_card\)    async def handle_auth\(request: Request\) -> PlainTextResponse:        await agent_executor\.on_auth_callback\(            str\(request\.query_params\.get\('state'\)\), str\(request\.url\)        \)        return PlainTextResponse\('Authentication successful\.'\)    request_handler = DefaultRequestHandler\(        agent_executor=agent_executor, task_store=InMemoryTaskStore\(\)    \)    a2a_app = A2AStarletteApplication\(        agent_card=agent_card, http_handler=request_handler    \)    routes = a2a_app\.routes\(\)    routes\.append\(        Route\(            path='/authenticate',            methods=\['GET'\],            endpoint=handle_auth,        \)    \)    app = Starlette\(routes=routes\)    uvicorn\.run\(app, host=host, port=port\) if __name__ == '__main__':    main\(\)` \|
\| :---- \|'''

# The new formatted code
new_code = '''```python
def main(host: str, port: int):
    # Verify an API key is set.
    # Not required if using Vertex AI APIs.
    if os.getenv('GOOGLE_GENAI_USE_VERTEXAI') != 'TRUE' and not os.getenv(
        'GOOGLE_API_KEY'
    ):
        raise ValueError(
            'GOOGLE_API_KEY environment variable not set and '
            'GOOGLE_GENAI_USE_VERTEXAI is not TRUE.'
        )

    skill = AgentSkill(
        id='check_availability',
        name='Check Availability',
        description="Checks a user's availability for a time using their Google Calendar",
        tags=['calendar'],
        examples=['Am I free from 10am to 11am tomorrow?'],
    )

    agent_card = AgentCard(
        name='Calendar Agent',
        description="An agent that can manage a user's calendar",
        url=f'http://{host}:{port}/',
        version='1.0.0',
        defaultInputModes=['text'],
        defaultOutputModes=['text'],
        capabilities=AgentCapabilities(streaming=True),
        skills=[skill],
    )

    adk_agent = asyncio.run(create_agent(
        client_id=os.getenv('GOOGLE_CLIENT_ID'),
        client_secret=os.getenv('GOOGLE_CLIENT_SECRET'),
    ))

    runner = Runner(
        app_name=agent_card.name,
        agent=adk_agent,
        artifact_service=InMemoryArtifactService(),
        session_service=InMemorySessionService(),
        memory_service=InMemoryMemoryService(),
    )

    agent_executor = ADKAgentExecutor(runner, agent_card)

    async def handle_auth(request: Request) -> PlainTextResponse:
        await agent_executor.on_auth_callback(
            str(request.query_params.get('state')), str(request.url)
        )
        return PlainTextResponse('Authentication successful.')

    request_handler = DefaultRequestHandler(
        agent_executor=agent_executor,
        task_store=InMemoryTaskStore()
    )

    a2a_app = A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler
    )

    routes = a2a_app.routes()
    routes.append(
        Route(
            path='/authenticate',
            methods=['GET'],
            endpoint=handle_auth,
        )
    )

    app = Starlette(routes=routes)
    uvicorn.run(app, host=host, port=port)


if __name__ == '__main__':
    main()
```'''

# Replace using regex
content = re.sub(old_code, new_code, content, flags=re.DOTALL)

# Write back
with open('Chapter 15_ Inter-Agent Communication (A2A).md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Code formatting completed successfully")
