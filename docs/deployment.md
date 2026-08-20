# 🚀 Guia de Deployment

## Pré-requisitos

- Azure Account (criar em https://azure.microsoft.com/pt-br/free/)
- Azure CLI instalado
- Visual Studio Code com extensão Azure Functions
- Node.js ou .NET SDK instalado

## Passo 1: Preparar Ambiente Local

### Instalar Azure CLI
```bash
# Windows (via Chocolatey)
choco install azure-cli

# macOS (via Homebrew)
brew install azure-cli

# Linux
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
```

### Instalar Azure Functions Core Tools
```bash
npm install -g azure-functions-core-tools@4 --unsafe-perm true
```

### Fazer Login no Azure
```bash
az login
```

## Passo 2: Criar Recursos no Azure

### Criar Resource Group
```bash
az group create \
  --name rg-serverless-app \
  --location eastus
```

### Criar Storage Account
```bash
az storage account create \
  --name stserverlessapp \
  --resource-group rg-serverless-app \
  --location eastus \
  --sku Standard_LRS
```

### Criar Function App
```bash
az functionapp create \
  --resource-group rg-serverless-app \
  --consumption-plan-location eastus \
  --runtime node \
  --runtime-version 18 \
  --functions-version 4 \
  --name func-serverless-app \
  --storage-account stserverlessapp
```

## Passo 3: Desenvolver Localmente

### Criar Novo Projeto
```bash
func init MyServerlessApp --python
cd MyServerlessApp
```

### Criar Nova Função
```bash
func new --name HttpTriggerExample --template "HTTP trigger"
```

### Estrutura da Função
```
HttpTriggerExample/
├── function_app.py
├── function.json
└── README.md
```

### Editar function_app.py
```python
import azure.functions as func

app = func.FunctionApp()

@app.function_name("HttpTriggerExample")
@app.route(route="hello", methods=["GET", "POST"])
def http_trigger(req: func.HttpRequest) -> func.HttpResponse:
    name = req.params.get('name')
    if not name:
        try:
            req_body = req.get_json()
            name = req_body.get('name')
        except ValueError:
            pass
    
    if name:
        return func.HttpResponse(f"Hello {name}!")
    else:
        return func.HttpResponse(
            "Please pass a name on the query string or in the request body",
            status_code=400
        )
```

### Testar Localmente
```bash
func start
```

Acessar: `http://localhost:7071/api/hello?name=Vinicius`

## Passo 4: Deploy para Azure

### Opção 1: Deploy via Azure CLI
```bash
func azure functionapp publish func-serverless-app
```

### Opção 2: Deploy via Visual Studio Code
1. Abrir Command Palette (Ctrl+Shift+P)
2. Digitar "Azure Functions: Deploy to Function App"
3. Selecionar a Function App
4. Confirmar

### Opção 3: Deploy via GitHub Actions
```yaml
name: Deploy to Azure Functions

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Setup Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Deploy to Azure Functions
      uses: Azure/functions-action@v1
      with:
        app-name: 'func-serverless-app'
        slot-name: 'production'
        package: '.'
        publish-profile: ${{ secrets.AZURE_FUNCTIONAPP_PUBLISH_PROFILE }}
```

## Passo 5: Configurar Application Insights

### Criar Application Insights
```bash
az monitor app-insights component create \
  --app insights-serverless-app \
  --location eastus \
  --resource-group rg-serverless-app
```

### Conectar à Function App
```bash
az functionapp config appsettings set \
  --name func-serverless-app \
  --resource-group rg-serverless-app \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY=<key>
```

## Passo 6: Configurar Variáveis de Ambiente

### Criar local.settings.json (Desenvolvimento)
```json
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "DefaultEndpointsProtocol=https;...",
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "APPINSIGHTS_INSTRUMENTATIONKEY": "your-key",
    "CustomSetting": "value"
  }
}
```

### Configurar no Azure (Produção)
```bash
az functionapp config appsettings set \
  --name func-serverless-app \
  --resource-group rg-serverless-app \
  --settings CustomSetting="value"
```

## Passo 7: Monitoramento

### Ver Logs em Tempo Real
```bash
az webapp log tail \
  --name func-serverless-app \
  --resource-group rg-serverless-app
```

### Ver Métricas
```bash
az monitor metrics list \
  --resource /subscriptions/{subscription}/resourceGroups/rg-serverless-app/providers/Microsoft.Web/sites/func-serverless-app \
  --metric "FunctionExecutionCount"
```

## Passo 8: Escalar

### Mudar para Premium Plan
```bash
az appservice plan create \
  --name plan-premium \
  --resource-group rg-serverless-app \
  --sku EP1 \
  --is-linux

az functionapp update \
  --name func-serverless-app \
  --resource-group rg-serverless-app \
  --plan plan-premium
```

## Troubleshooting

### Erro: "Function not found"
```bash
# Verificar se a função está deployada
func list

# Fazer deploy novamente
func azure functionapp publish func-serverless-app
```

### Erro: "Storage account not found"
```bash
# Verificar storage account
az storage account list --resource-group rg-serverless-app

# Atualizar connection string
az functionapp config appsettings set \
  --name func-serverless-app \
  --resource-group rg-serverless-app \
  --settings AzureWebJobsStorage="<connection-string>"
```

### Erro: "Cold start"
```bash
# Mudar para Premium Plan (instâncias pré-aquecidas)
az appservice plan create \
  --name plan-premium \
  --resource-group rg-serverless-app \
  --sku EP1
```

## Limpeza de Recursos

### Deletar Resource Group (deleta tudo)
```bash
az group delete \
  --name rg-serverless-app \
  --yes
```

### Deletar apenas Function App
```bash
az functionapp delete \
  --name func-serverless-app \
  --resource-group rg-serverless-app
```

## Checklist de Deployment

- [ ] Ambiente local testado
- [ ] Variáveis de ambiente configuradas
- [ ] Application Insights conectado
- [ ] Logs e monitoramento ativados
- [ ] Testes de carga realizados
- [ ] Documentação atualizada
- [ ] Backup configurado
- [ ] Alertas configurados
- [ ] Segurança validada
- [ ] Custos estimados

## Referências

- [Azure Functions Deployment](https://docs.microsoft.com/pt-br/azure/azure-functions/functions-deployment-technologies)
- [Azure CLI Reference](https://docs.microsoft.com/pt-br/cli/azure/)
- [GitHub Actions for Azure](https://github.com/Azure/actions)
