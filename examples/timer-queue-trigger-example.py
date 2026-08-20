"""
Exemplos de Azure Functions com Timer Trigger e Queue Trigger

Demonstra como criar funções que executam em horários agendados
e processam mensagens de filas.
"""

import azure.functions as func
import json
import logging
from datetime import datetime

app = func.FunctionApp()


# ============================================================================
# TIMER TRIGGER EXAMPLES
# ============================================================================

@app.function_name("ScheduledTask")
@app.schedule_trigger(schedule="0 */5 * * * *")  # A cada 5 minutos
def scheduled_task(myTimer: func.TimerRequest) -> None:
    """
    Executa uma tarefa em horários agendados.
    
    Expressão CRON: "0 */5 * * * *"
    - Segundo: 0
    - Minuto: */5 (a cada 5 minutos)
    - Hora: * (toda hora)
    - Dia do mês: * (todo dia)
    - Mês: * (todo mês)
    - Dia da semana: * (todo dia da semana)
    
    Exemplos de agendamento:
    - "0 0 * * * *" - Todos os dias à meia-noite
    - "0 0 0 * * *" - Todo dia 1º do mês
    - "0 0 9 * * MON" - Toda segunda-feira às 9 da manhã
    - "0 */30 * * * *" - A cada 30 minutos
    """
    logging.info(f"Scheduled task executed at {datetime.now()}")
    
    if myTimer.past_executions:
        logging.info(f"Last execution: {myTimer.past_executions[-1]}")
    
    # Sua lógica aqui
    logging.info("Task completed successfully")


@app.function_name("DailyReport")
@app.schedule_trigger(schedule="0 0 9 * * *")  # Todos os dias às 9 da manhã
def daily_report(myTimer: func.TimerRequest) -> None:
    """
    Gera relatório diário.
    
    Executa: Todos os dias às 9 da manhã
    """
    logging.info("Generating daily report...")
    
    try:
        # Simular geração de relatório
        report_data = {
            "date": datetime.now().isoformat(),
            "total_users": 1000,
            "total_orders": 500,
            "total_revenue": 50000.00
        }
        
        # Salvar relatório (em um banco de dados, blob storage, etc)
        logging.info(f"Report generated: {json.dumps(report_data)}")
        
    except Exception as e:
        logging.error(f"Error generating report: {str(e)}")


@app.function_name("CleanupOldData")
@app.schedule_trigger(schedule="0 0 2 * * *")  # Todos os dias às 2 da manhã
def cleanup_old_data(myTimer: func.TimerRequest) -> None:
    """
    Limpa dados antigos do sistema.
    
    Executa: Todos os dias às 2 da manhã
    """
    logging.info("Starting cleanup of old data...")
    
    try:
        # Simular limpeza
        deleted_count = 0
        
        # Conectar ao banco de dados e deletar registros antigos
        # deleted_count = delete_records_older_than(days=30)
        
        logging.info(f"Cleanup completed. Deleted {deleted_count} records")
        
    except Exception as e:
        logging.error(f"Error during cleanup: {str(e)}")


# ============================================================================
# QUEUE TRIGGER EXAMPLES
# ============================================================================

@app.function_name("ProcessQueueMessage")
@app.queue_trigger(arg_name="msg", queue_name="myqueue")
def process_queue_message(msg: func.QueueMessage) -> None:
    """
    Processa mensagens de uma fila.
    
    A função é acionada automaticamente quando uma mensagem é adicionada
    à fila 'myqueue'.
    
    Exemplo de mensagem:
        {
            "order_id": "123",
            "customer_name": "John Doe",
            "amount": 99.99
        }
    """
    logging.info(f"Processing queue message: {msg.get_body().decode()}")
    
    try:
        # Obter dados da mensagem
        message_data = json.loads(msg.get_body().decode())
        
        # Processar
        order_id = message_data.get('order_id')
        customer_name = message_data.get('customer_name')
        amount = message_data.get('amount')
        
        logging.info(f"Processing order {order_id} for {customer_name}")
        
        # Sua lógica de processamento aqui
        # - Validar pedido
        # - Atualizar banco de dados
        # - Enviar email de confirmação
        # - etc
        
        logging.info(f"Order {order_id} processed successfully")
        
    except json.JSONDecodeError:
        logging.error("Invalid JSON in queue message")
    except Exception as e:
        logging.error(f"Error processing queue message: {str(e)}")
        # A mensagem será retentada automaticamente


@app.function_name("ProcessOrderQueue")
@app.queue_trigger(arg_name="order", queue_name="orders")
def process_order_queue(order: func.QueueMessage) -> None:
    """
    Processa pedidos de uma fila.
    
    Padrão de uso:
    1. Cliente envia pedido via HTTP
    2. HTTP Function adiciona à fila
    3. Queue Function processa assincronamente
    """
    logging.info("Processing order from queue...")
    
    try:
        order_data = json.loads(order.get_body().decode())
        
        # Validar pedido
        if not validate_order(order_data):
            logging.warning(f"Invalid order: {order_data}")
            return
        
        # Processar pedido
        process_payment(order_data)
        update_inventory(order_data)
        send_confirmation_email(order_data)
        
        logging.info(f"Order {order_data['id']} processed successfully")
        
    except Exception as e:
        logging.error(f"Error processing order: {str(e)}")
        raise  # Retentar


@app.function_name("ProcessEmailQueue")
@app.queue_trigger(arg_name="email_msg", queue_name="emails")
def process_email_queue(email_msg: func.QueueMessage) -> None:
    """
    Processa emails de uma fila.
    
    Exemplo de mensagem:
        {
            "to": "user@example.com",
            "subject": "Welcome",
            "body": "Welcome to our service!"
        }
    """
    logging.info("Processing email from queue...")
    
    try:
        email_data = json.loads(email_msg.get_body().decode())
        
        # Enviar email
        send_email(
            to=email_data['to'],
            subject=email_data['subject'],
            body=email_data['body']
        )
        
        logging.info(f"Email sent to {email_data['to']}")
        
    except Exception as e:
        logging.error(f"Error sending email: {str(e)}")
        raise


# ============================================================================
# HELPER FUNCTIONS (Simuladas)
# ============================================================================

def validate_order(order_data: dict) -> bool:
    """Valida um pedido"""
    required_fields = ['id', 'customer', 'amount']
    return all(field in order_data for field in required_fields)


def process_payment(order_data: dict) -> None:
    """Processa pagamento"""
    logging.info(f"Processing payment for order {order_data['id']}")


def update_inventory(order_data: dict) -> None:
    """Atualiza inventário"""
    logging.info(f"Updating inventory for order {order_data['id']}")


def send_confirmation_email(order_data: dict) -> None:
    """Envia email de confirmação"""
    logging.info(f"Sending confirmation email to {order_data['customer']}")


def send_email(to: str, subject: str, body: str) -> None:
    """Envia email"""
    logging.info(f"Sending email to {to}: {subject}")


# ============================================================================
# PADRÃO: HTTP TRIGGER + QUEUE TRIGGER
# ============================================================================

@app.function_name("CreateOrder")
@app.route(route="orders", methods=["POST"])
def create_order(req: func.HttpRequest) -> func.HttpResponse:
    """
    Cria um pedido e adiciona à fila para processamento assíncrono.
    
    Padrão: Separar recebimento de processamento
    - HTTP Function: Recebe e valida rapidamente
    - Queue Function: Processa assincronamente
    """
    logging.info("Creating order...")
    
    try:
        # Obter dados
        order_data = req.get_json()
        
        # Validar
        if not validate_order(order_data):
            return func.HttpResponse(
                json.dumps({"error": "Invalid order data"}),
                status_code=400,
                mimetype="application/json"
            )
        
        # Adicionar à fila para processamento assíncrono
        # (Isso seria feito com uma output binding)
        logging.info(f"Order {order_data['id']} added to queue")
        
        # Retornar resposta imediata ao cliente
        return func.HttpResponse(
            json.dumps({
                "status": "accepted",
                "order_id": order_data['id'],
                "message": "Order received and queued for processing"
            }),
            status_code=202,  # Accepted
            mimetype="application/json"
        )
        
    except Exception as e:
        logging.error(f"Error creating order: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": "Internal server error"}),
            status_code=500,
            mimetype="application/json"
        )
