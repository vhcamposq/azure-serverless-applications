# 🚀 Azure Serverless Applications

Projeto prático de **Arquitetura Serverless no Microsoft Azure**, explorando Azure Functions, Logic Apps, WebJobs e as melhores práticas de desenvolvimento.

## 📋 Descrição

Este projeto demonstra como arquitetar e desenvolver aplicações serverless no Azure, incluindo:

- **Azure Functions** - Computação serverless sob demanda
- **Azure Logic Apps** - Automação de workflows
- **Azure WebJobs** - Execução de tarefas em background
- **Azure Service Bus** - Mensageria corporativa
- **Comparação e melhores práticas**

## 🎯 Objetivos

✅ Explorar as diferenças funcionais entre Azure Functions, Logic Apps e WebJobs
✅ Descrever as opções de plano de hospedagem do Azure Functions
✅ Entender como o Azure Functions escala para atender às necessidades dos negócios
✅ Implementar exemplos práticos de cada serviço
✅ Documentar arquitetura e padrões

## 📊 Comparação: Azure Functions vs Logic Apps vs WebJobs

| Característica | Azure Functions | Logic Apps | WebJobs |
|---|---|---|---|
| **Modelo** | Serverless | Serverless | App Service |
| **Triggers** | HTTP, Timer, Queue, Blob, etc | 200+ conectores | Timer, Queue, Blob |
| **Linguagens** | C#, JS, Python, Java, PowerShell | Designer visual | C#, Script |
| **Escalabilidade** | Auto-scale | Auto-scale | Manual/Auto |
| **Custo** | Pay-per-execution | Pay-per-execution | App Service Plan |
| **Tempo Execução** | 5-10 min (Consumption) | Ilimitado | Ilimitado |
| **Melhor Para** | Processamento rápido | Workflows complexos | Tarefas long-running |

## 🏗️ Planos de Hospedagem do Azure Functions

### 1. **Consumption Plan** (Plano de Consumo)
- ✅ Escala automaticamente
- ✅ Pagamento apenas por execução
- ✅ Timeout padrão de 5 minutos (máx 10)
- ⚠️ Cold start possível
- 💰 Mais econômico para cargas variáveis

### 2. **Premium Plan**
- ✅ Instâncias pré-aquecidas (sem cold start)
- ✅ Conectividade VNet
- ✅ Execução ilimitada
- ✅ Hardware mais poderoso
- 💰 Custo intermediário

### 3. **Dedicated (App Service) Plan**
- ✅ Executa em VMs dedicadas
- ✅ Ideal para cenários long-running
- ✅ Escala manual ou auto-scale
- ✅ Custo previsível
- 💰 Mais caro, mas previsível

## 🏛️ Arquitetura Típica

```
┌─────────────────────────────────────────────────────────────┐
│                    Event Sources                            │
│  (HTTP, Timer, Queue, Blob, Service Bus, etc)              │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
        ┌────────────────────────────┐
        │   Azure Functions          │
        │  (Processamento)           │
        │  - Validação              │
        │  - Transformação          │
        │  - Enriquecimento         │
        └────────────┬───────────────┘
                     │
        ┌────────────┴───────────────┐
        │                            │
        ▼                            ▼
┌──────────────────┐      ┌──────────────────┐
│ Service Bus      │      │ Storage          │
│ (Mensageria)     │      │ (Persistência)   │
└────────┬─────────┘      └──────────────────┘
         │
         ▼
┌──────────────────────────┐
│   Logic Apps             │
│  (Orquestração)          │
│  - Notificações          │
│  - Integrações           │
│  - Workflows             │
└──────────────────────────┘
```

## 📁 Estrutura do Projeto

```
azure-serverless-applications/
├── src/                          # Código-fonte
│   ├── http-trigger/            # Azure Function com HTTP Trigger
│   ├── timer-trigger/           # Azure Function com Timer Trigger
│   ├── queue-trigger/           # Azure Function com Queue Trigger
│   └── blob-trigger/            # Azure Function com Blob Trigger
├── docs/                         # Documentação
│   ├── architecture.md          # Arquitetura
│   ├── deployment.md            # Guia de deployment
│   └── best-practices.md        # Melhores práticas
├── examples/                     # Exemplos práticos
│   ├── logic-app-example.json   # Exemplo de Logic App
│   └── webjob-example.cs        # Exemplo de WebJob
├── .gitignore
├── README.md
└── LICENSE
```

## 🚀 Como Começar

### Pré-requisitos

- **Azure Account** - [Conta gratuita](https://azure.microsoft.com/pt-br/free/)
- **Azure CLI** - [Instalar](https://docs.microsoft.com/pt-br/cli/azure/install-azure-cli)
- **Visual Studio Code** - [Instalar](https://code.visualstudio.com/)
- **Azure Functions Core Tools** - [Instalar](https://docs.microsoft.com/pt-br/azure/azure-functions/functions-run-local)
- **Node.js** ou **.NET SDK** (dependendo da linguagem)

### Instalação Local

```bash
# 1. Clonar repositório
git clone https://github.com/vhcamposq/azure-serverless-applications.git
cd azure-serverless-applications

# 2. Instalar Azure Functions Core Tools
npm install -g azure-functions-core-tools@4 --unsafe-perm true

# 3. Criar nova função
func new --name HttpTriggerExample --template "HTTP trigger"

# 4. Executar localmente
func start

# 5. Testar
curl http://localhost:7071/api/HttpTriggerExample?name=Vinicius
```

## 📚 Tipos de Triggers do Azure Functions

### HTTP Trigger
```csharp
[FunctionName("HttpTriggerExample")]
public static async Task<IActionResult> Run(
    [HttpTrigger(AuthorizationLevel.Function, "get", "post")] HttpRequest req)
{
    return new OkObjectResult("Hello from Azure Functions!");
}
```

### Timer Trigger
```csharp
[FunctionName("TimerTriggerExample")]
public static void Run(
    [TimerTrigger("0 */5 * * * *")] TimerInfo myTimer)
{
    // Executa a cada 5 minutos
}
```

### Queue Trigger
```csharp
[FunctionName("QueueTriggerExample")]
public static void Run(
    [QueueTrigger("myqueue-items")] string myQueueItem)
{
    // Processa mensagens da fila
}
```

### Blob Trigger
```csharp
[FunctionName("BlobTriggerExample")]
public static void Run(
    [BlobTrigger("samples-workitems/{name}")] Stream myBlob,
    string name)
{
    // Processa blobs quando criados/modificados
}
```

## 🔐 Segurança

### Boas Práticas Implementadas

✅ **Autenticação e Autorização**
- Authorization Levels (Anonymous, Function, Admin)
- Azure AD Integration
- Managed Identities

✅ **Proteção de Dados**
- Variáveis de ambiente para secrets
- Azure Key Vault integration
- Encryption at rest e in transit

✅ **Monitoramento e Logging**
- Application Insights
- Structured logging
- Distributed tracing

## 📊 Monitoramento e Observabilidade

### Application Insights
```csharp
private static ILogger log;

[FunctionName("MonitoredFunction")]
public static async Task<IActionResult> Run(
    [HttpTrigger(AuthorizationLevel.Function, "get")] HttpRequest req,
    ILogger log)
{
    log.LogInformation("Função iniciada");
    
    // Seu código aqui
    
    return new OkObjectResult("Sucesso!");
}
```

## 💰 Estimativa de Custos

### Consumption Plan
- **Execuções**: $0.20 por 1 milhão de execuções
- **Tempo de execução**: $0.000001667 por GB-segundo
- **Exemplo**: 1 milhão de execuções/mês = ~$20

### Premium Plan
- **Instâncias**: ~$200-500/mês
- **Melhor para**: Aplicações com tráfego consistente

### Dedicated Plan
- **App Service Plan**: $10-100+/mês
- **Melhor para**: Aplicações long-running

## 🔗 Recursos Úteis

### Documentação Oficial
- [Azure Functions Documentation](https://docs.microsoft.com/pt-br/azure/azure-functions/)
- [Azure Logic Apps Documentation](https://docs.microsoft.com/pt-br/azure/logic-apps/)
- [Azure WebJobs Documentation](https://docs.microsoft.com/pt-br/azure/app-service/webjobs-create)
- [Azure Service Bus Documentation](https://docs.microsoft.com/pt-br/azure/service-bus-messaging/)

### Tutoriais
- [Azure Functions Quickstart](https://docs.microsoft.com/pt-br/azure/azure-functions/functions-create-first-function-vs-code)
- [Build Serverless Apps](https://docs.microsoft.com/pt-br/learn/paths/build-serverless-applications-with-azure-functions/)

## 🆘 Troubleshooting

### Erro: "Cold Start"
**Solução**: Use Premium Plan ou Dedicated Plan para instâncias pré-aquecidas

### Erro: "Timeout"
**Solução**: Aumente o timeout ou use Dedicated Plan para execução ilimitada

### Erro: "Connection String"
**Solução**: Use Azure Key Vault para armazenar secrets

## 📝 Licença

MIT

## 👨‍💼 Autor

**Vinicius Hernandez Campos Quadros**

---

**Desenvolvido com ❤️ para a comunidade de Cloud e DevOps**
