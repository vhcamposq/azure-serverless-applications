# ✨ Melhores Práticas para Azure Serverless

## 1. Design de Funções

### ✅ Faça
```python
# Função pequena e focada
@app.function_name("ProcessOrder")
@app.route(route="orders", methods=["POST"])
def process_order(req: func.HttpRequest) -> func.HttpResponse:
    """Processa um pedido individual"""
    order_id = req.params.get('order_id')
    
    # Validação
    if not order_id:
        return func.HttpResponse("Order ID required", status_code=400)
    
    # Processamento
    result = validate_order(order_id)
    
    return func.HttpResponse(json.dumps(result), mimetype="application/json")
```

### ❌ Evite
```python
# Função grande com múltiplas responsabilidades
@app.function_name("DoEverything")
@app.route(route="everything", methods=["POST"])
def do_everything(req: func.HttpRequest) -> func.HttpResponse:
    # Processa pedidos
    # Envia emails
    # Atualiza banco de dados
    # Gera relatórios
    # ... muito código aqui
    pass
```

**Princípio**: Single Responsibility Principle (SRP)

---

## 2. Tratamento de Erros

### ✅ Faça
```python
import logging

@app.function_name("SafeFunction")
@app.route(route="safe")
def safe_function(req: func.HttpRequest) -> func.HttpResponse:
    try:
        # Seu código aqui
        result = process_data(req)
        return func.HttpResponse(json.dumps(result))
    
    except ValueError as e:
        logging.error(f"Validation error: {str(e)}")
        return func.HttpResponse("Invalid input", status_code=400)
    
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        return func.HttpResponse("Internal server error", status_code=500)
```

### ❌ Evite
```python
# Sem tratamento de erros
@app.function_name("UnsafeFunction")
@app.route(route="unsafe")
def unsafe_function(req: func.HttpRequest) -> func.HttpResponse:
    result = process_data(req)  # Pode falhar!
    return func.HttpResponse(json.dumps(result))
```

---

## 3. Segurança

### ✅ Faça
```python
import os
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

# Usar Azure Key Vault para secrets
def get_secret(secret_name):
    credential = DefaultAzureCredential()
    client = SecretClient(
        vault_url=os.environ["KEY_VAULT_URL"],
        credential=credential
    )
    return client.get_secret(secret_name).value

# Usar variáveis de ambiente
api_key = os.environ.get("API_KEY")

# Validar entrada
def validate_input(data):
    if not isinstance(data, dict):
        raise ValueError("Invalid input format")
    return data
```

### ❌ Evite
```python
# Hardcoded secrets
API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "password123"

# Sem validação
def process_data(data):
    # Usar data diretamente sem validar
    return data["field"]  # Pode falhar!
```

---

## 4. Performance

### ✅ Faça
```python
# Reutilizar conexões
import aiohttp

# Global (reutilizado entre execuções)
session = None

@app.function_name("PerformantFunction")
@app.route(route="fast")
async def performant_function(req: func.HttpRequest) -> func.HttpResponse:
    global session
    
    if session is None:
        session = aiohttp.ClientSession()
    
    # Usar sessão existente
    async with session.get("https://api.example.com") as resp:
        data = await resp.json()
    
    return func.HttpResponse(json.dumps(data))
```

### ❌ Evite
```python
# Criar nova conexão a cada execução
@app.function_name("SlowFunction")
@app.route(route="slow")
async def slow_function(req: func.HttpRequest) -> func.HttpResponse:
    # Nova sessão a cada vez!
    async with aiohttp.ClientSession() as session:
        async with session.get("https://api.example.com") as resp:
            data = await resp.json()
    
    return func.HttpResponse(json.dumps(data))
```

---

## 5. Logging e Monitoramento

### ✅ Faça
```python
import logging
from azure.monitor.opentelemetry import configure_azure_monitor

# Configurar Azure Monitor
configure_azure_monitor()

@app.function_name("MonitoredFunction")
@app.route(route="monitored")
def monitored_function(req: func.HttpRequest) -> func.HttpResponse:
    logger = logging.getLogger(__name__)
    
    # Logging estruturado
    logger.info("Function started", extra={
        "user_id": req.params.get("user_id"),
        "timestamp": datetime.now().isoformat()
    })
    
    try:
        result = process_request(req)
        logger.info("Function completed successfully")
        return func.HttpResponse(json.dumps(result))
    
    except Exception as e:
        logger.error(f"Function failed: {str(e)}", exc_info=True)
        raise
```

### ❌ Evite
```python
# Sem logging
@app.function_name("UnmonitoredFunction")
@app.route(route="unmonitored")
def unmonitored_function(req: func.HttpRequest) -> func.HttpResponse:
    result = process_request(req)
    return func.HttpResponse(json.dumps(result))
```

---

## 6. Escalabilidade

### ✅ Faça
```python
# Usar Queue Trigger para processamento assíncrono
@app.queue_trigger(arg_name="msg", queue_name="myqueue")
def process_queue_message(msg: func.QueueMessage) -> None:
    """Processa mensagens da fila de forma assíncrona"""
    logging.info(f"Processing message: {msg.get_body().decode()}")
    
    # Processamento pesado aqui
    # Não bloqueia o cliente

# Usar Timer Trigger para tarefas agendadas
@app.schedule_trigger(schedule="0 */5 * * * *")
def scheduled_task(myTimer: func.TimerRequest) -> None:
    """Executa a cada 5 minutos"""
    logging.info(f"Scheduled task executed at {myTimer.past_executions}")
```

### ❌ Evite
```python
# Processamento síncrono pesado em HTTP Trigger
@app.function_name("SlowHttpFunction")
@app.route(route="slow")
def slow_http_function(req: func.HttpRequest) -> func.HttpResponse:
    # Processamento pesado aqui bloqueia o cliente!
    for i in range(1000000):
        heavy_operation()
    
    return func.HttpResponse("Done")
```

---

## 7. Custo-Eficiência

### ✅ Faça
```python
# Escolher o plano certo
# - Consumption: Cargas variáveis
# - Premium: Tráfego consistente
# - Dedicated: Aplicações long-running

# Otimizar tempo de execução
@app.function_name("OptimizedFunction")
@app.route(route="optimized")
def optimized_function(req: func.HttpRequest) -> func.HttpResponse:
    # Executar apenas o necessário
    if not is_valid_request(req):
        return func.HttpResponse("Invalid", status_code=400)
    
    # Usar cache quando possível
    result = get_cached_result(req.params.get("id"))
    
    return func.HttpResponse(json.dumps(result))
```

### ❌ Evite
```python
# Deixar funções rodando desnecessariamente
@app.function_name("ExpensiveFunction")
@app.route(route="expensive")
def expensive_function(req: func.HttpRequest) -> func.HttpResponse:
    # Fazer operações desnecessárias
    for i in range(1000000):
        unnecessary_operation()
    
    # Não usar cache
    result = fetch_from_api_every_time()
    
    return func.HttpResponse(json.dumps(result))
```

---

## 8. Versionamento

### ✅ Faça
```python
# Versionar suas APIs
@app.function_name("GetUserV1")
@app.route(route="api/v1/users/{user_id}")
def get_user_v1(req: func.HttpRequest) -> func.HttpResponse:
    user_id = req.route_params.get("user_id")
    # Implementação v1
    return func.HttpResponse(json.dumps({"version": "1.0"}))

@app.function_name("GetUserV2")
@app.route(route="api/v2/users/{user_id}")
def get_user_v2(req: func.HttpRequest) -> func.HttpResponse:
    user_id = req.route_params.get("user_id")
    # Implementação v2 (melhorada)
    return func.HttpResponse(json.dumps({"version": "2.0"}))
```

### ❌ Evite
```python
# Quebrar compatibilidade
@app.function_name("GetUser")
@app.route(route="api/users/{user_id}")
def get_user(req: func.HttpRequest) -> func.HttpResponse:
    # Mudança quebra clientes existentes!
    return func.HttpResponse(json.dumps({"new_format": "..."}))
```

---

## 9. Testes

### ✅ Faça
```python
import unittest
from unittest.mock import patch

class TestMyFunction(unittest.TestCase):
    def test_valid_input(self):
        # Arrange
        req = MockRequest({"name": "John"})
        
        # Act
        response = my_function(req)
        
        # Assert
        self.assertEqual(response.status_code, 200)
    
    def test_invalid_input(self):
        # Arrange
        req = MockRequest({})
        
        # Act
        response = my_function(req)
        
        # Assert
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
```

### ❌ Evite
```python
# Sem testes
# Testar apenas em produção
# Não testar casos de erro
```

---

## 10. Documentação

### ✅ Faça
```python
@app.function_name("WellDocumentedFunction")
@app.route(route="documented")
def well_documented_function(req: func.HttpRequest) -> func.HttpResponse:
    """
    Processa um pedido e retorna o resultado.
    
    Args:
        req (func.HttpRequest): Requisição HTTP com parâmetro 'order_id'
    
    Returns:
        func.HttpResponse: JSON com resultado do processamento
    
    Raises:
        ValueError: Se order_id não for fornecido
    
    Example:
        GET /api/documented?order_id=123
        Response: {"status": "processed", "order_id": "123"}
    """
    order_id = req.params.get("order_id")
    if not order_id:
        raise ValueError("order_id is required")
    
    result = process_order(order_id)
    return func.HttpResponse(json.dumps(result))
```

### ❌ Evite
```python
# Sem documentação
@app.function_name("UndocumentedFunction")
@app.route(route="undocumented")
def undocumented_function(req: func.HttpRequest) -> func.HttpResponse:
    # O que faz?
    # Quais parâmetros?
    # O que retorna?
    return func.HttpResponse("???")
```

---

## Checklist de Qualidade

- [ ] Função tem uma única responsabilidade
- [ ] Tratamento de erros implementado
- [ ] Secrets em Azure Key Vault
- [ ] Entrada validada
- [ ] Logging estruturado
- [ ] Testes unitários
- [ ] Documentação completa
- [ ] Performance otimizada
- [ ] Segurança validada
- [ ] Custos estimados

## Referências

- [Azure Functions Best Practices](https://docs.microsoft.com/pt-br/azure/azure-functions/functions-best-practices)
- [Azure Security Best Practices](https://docs.microsoft.com/pt-br/azure/security/fundamentals/best-practices-and-patterns)
- [Python Best Practices](https://pep8.org/)
