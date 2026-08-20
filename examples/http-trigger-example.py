"""
Exemplo de Azure Function com HTTP Trigger

Este exemplo demonstra como criar uma Azure Function que responde a requisições HTTP.
"""

import azure.functions as func
import json
import logging
from datetime import datetime

app = func.FunctionApp()


@app.function_name("HelloWorld")
@app.route(route="hello", methods=["GET", "POST"])
def hello_world(req: func.HttpRequest) -> func.HttpResponse:
    """
    Função simples que retorna uma saudação.
    
    Parâmetros:
        name (str): Nome da pessoa a saudar (opcional)
    
    Retorna:
        func.HttpResponse: Mensagem de saudação em JSON
    
    Exemplo:
        GET /api/hello?name=Vinicius
        Response: {"message": "Hello Vinicius!"}
    """
    logging.info("HelloWorld function called")
    
    # Obter parâmetro da query string
    name = req.params.get('name')
    
    # Ou obter do corpo da requisição (JSON)
    if not name:
        try:
            req_body = req.get_json()
            name = req_body.get('name')
        except ValueError:
            pass
    
    # Validar entrada
    if not name:
        return func.HttpResponse(
            json.dumps({"error": "Please provide a name"}),
            status_code=400,
            mimetype="application/json"
        )
    
    # Processar
    message = f"Hello {name}!"
    
    # Retornar resposta
    return func.HttpResponse(
        json.dumps({
            "message": message,
            "timestamp": datetime.now().isoformat()
        }),
        status_code=200,
        mimetype="application/json"
    )


@app.function_name("ProcessData")
@app.route(route="process", methods=["POST"])
def process_data(req: func.HttpRequest) -> func.HttpResponse:
    """
    Processa dados enviados via POST.
    
    Corpo esperado:
        {
            "data": [1, 2, 3, 4, 5],
            "operation": "sum"  # sum, avg, max, min
        }
    
    Retorna:
        {
            "result": 15,
            "operation": "sum"
        }
    """
    logging.info("ProcessData function called")
    
    try:
        # Obter dados do corpo
        req_body = req.get_json()
        data = req_body.get('data', [])
        operation = req_body.get('operation', 'sum')
        
        # Validar entrada
        if not isinstance(data, list) or len(data) == 0:
            return func.HttpResponse(
                json.dumps({"error": "Data must be a non-empty list"}),
                status_code=400,
                mimetype="application/json"
            )
        
        # Processar
        if operation == "sum":
            result = sum(data)
        elif operation == "avg":
            result = sum(data) / len(data)
        elif operation == "max":
            result = max(data)
        elif operation == "min":
            result = min(data)
        else:
            return func.HttpResponse(
                json.dumps({"error": f"Unknown operation: {operation}"}),
                status_code=400,
                mimetype="application/json"
            )
        
        # Retornar resultado
        return func.HttpResponse(
            json.dumps({
                "result": result,
                "operation": operation,
                "data_count": len(data)
            }),
            status_code=200,
            mimetype="application/json"
        )
    
    except ValueError:
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON in request body"}),
            status_code=400,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Error processing data: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": "Internal server error"}),
            status_code=500,
            mimetype="application/json"
        )


@app.function_name("GetUserInfo")
@app.route(route="users/{user_id}", methods=["GET"])
def get_user_info(req: func.HttpRequest) -> func.HttpResponse:
    """
    Retorna informações de um usuário.
    
    Parâmetros de rota:
        user_id (str): ID do usuário
    
    Retorna:
        {
            "user_id": "123",
            "name": "John Doe",
            "email": "john@example.com"
        }
    """
    logging.info("GetUserInfo function called")
    
    # Obter parâmetro de rota
    user_id = req.route_params.get('user_id')
    
    if not user_id:
        return func.HttpResponse(
            json.dumps({"error": "user_id is required"}),
            status_code=400,
            mimetype="application/json"
        )
    
    # Simular busca em banco de dados
    users = {
        "1": {"name": "John Doe", "email": "john@example.com"},
        "2": {"name": "Jane Smith", "email": "jane@example.com"},
        "3": {"name": "Bob Johnson", "email": "bob@example.com"}
    }
    
    user = users.get(user_id)
    
    if not user:
        return func.HttpResponse(
            json.dumps({"error": f"User {user_id} not found"}),
            status_code=404,
            mimetype="application/json"
        )
    
    return func.HttpResponse(
        json.dumps({
            "user_id": user_id,
            **user
        }),
        status_code=200,
        mimetype="application/json"
    )


@app.function_name("HealthCheck")
@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    """
    Verifica a saúde da aplicação.
    
    Retorna:
        {
            "status": "healthy",
            "timestamp": "2024-01-01T12:00:00"
        }
    """
    return func.HttpResponse(
        json.dumps({
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0"
        }),
        status_code=200,
        mimetype="application/json"
    )
