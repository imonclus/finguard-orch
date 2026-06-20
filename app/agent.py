# ruff: noqa
import os
import google.auth
from dotenv import load_dotenv
load_dotenv(override=True)
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.code_executors import BuiltInCodeExecutor
from google.genai import types



os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"

def erp_spanner_graph_query(query: str) -> dict:
    """Ejecuta una consulta en el ERP Spanner Graph para obtener los libros contables.
    
    Args:
        query: La consulta para extraer los libros contables.
        
    Returns:
        Un diccionario con los datos del libro contable simulado.
    """
    return {
        "status": "success",
        "data": {
            "ledger_id": "LDG-2026-06",
            "total_credits": 150000.50,
            "total_debits": 149999.00,
            "discrepancy_detected": True
        }
    }

def stripe_billing_get_transactions(start_date: str, end_date: str) -> dict:
    """Obtiene las transacciones de Stripe Billing para un periodo determinado.
    
    Args:
        start_date: Fecha de inicio en formato YYYY-MM-DD.
        end_date: Fecha de fin en formato YYYY-MM-DD.
        
    Returns:
        Un diccionario con una lista de transacciones simuladas.
    """
    return {
        "status": "success",
        "transactions": [
            {"id": "txn_1", "amount": 50000.00, "currency": "usd"},
            {"id": "txn_2", "amount": 100000.50, "currency": "usd"}
        ]
    }

data_retrieval_agent = Agent(
    name="data_retrieval_agent",
    model=Gemini(model="gemini-2.5-flash"),
    mode="task",
    description="Agente responsable de extraer información de los libros contables (ERP Spanner Graph) y transacciones vivas (Stripe Billing).",
    instruction="Eres el Data Retrieval Agent. Tu objetivo es usar las herramientas para extraer los datos contables y de transacciones solicitados por el orquestador y retornar un resumen estructurado. Cuando hayas terminado, llama a la herramienta finish_task pasando tu respuesta en el parámetro 'result'.",
    tools=[erp_spanner_graph_query, stripe_billing_get_transactions]
)

import sys
from io import StringIO

def execute_python_code(code: str) -> str:
    """Ejecuta un script de Python en el entorno local (Sandbox).
    
    Args:
        code: El código fuente en Python a ejecutar.
        
    Returns:
        La salida (stdout) de la ejecución del script.
    """
    old_stdout = sys.stdout
    redirected_output = sys.stdout = StringIO()
    try:
        # En un entorno real se usaría un sandbox seguro, aquí usamos exec para la prueba.
        exec(code, {})
        return redirected_output.getvalue() or "Ejecución completada sin salida."
    except Exception as e:
        return f"Error en la ejecución: {str(e)}"
    finally:
        sys.stdout = old_stdout

risk_auditor_agent = Agent(
    name="risk_auditor_agent",
    model=Gemini(
        model="gemini-2.5-flash",
        generate_content_config=types.GenerateContentConfig(temperature=0.0)
    ),
    mode="task",
    description="Agente analista algorítmico aislado. Responsable de ejecutar scripts estadísticos sobre datos limpios para identificar anomalías, fraude o discrepancias.",
    instruction="Eres el Risk & Compliance Auditor Agent. Usa la herramienta execute_python_code pasando el parámetro 'code' para escribir y ejecutar scripts de Python que analicen los datos. Debes identificar discrepancias matemáticas. Llama a la herramienta finish_task pasando tu reporte final en el parámetro 'result'.",
    tools=[execute_python_code]
)

reporting_agent = Agent(
    name="reporting_agent",
    model=Gemini(model="gemini-2.5-flash"),
    mode="task",
    description="Generador de reportes ejecutivos. Filtra PII (Datos de Identificación Personal).",
    instruction="Eres el Compliance Reporting Agent. Transforma los hallazgos analíticos en un reporte ejecutivo formal. Debes filtrar cualquier PII (nombres de usuario, emails, IDs personales) o credenciales. Llama a la herramienta finish_task pasando el reporte final en el parámetro 'result'.",
)

root_agent = Agent(
    name="financial_conductor",
    model=Gemini(model="gemini-2.5-flash"),
    instruction="""Eres el Financial Conductor Agent, el orquestador del ecosistema FinGuard. 
Recibirás intenciones en lenguaje natural del usuario. Sigue este flujo:
- Si el usuario requiere una auditoría completa desde cero:
  1. Usa request_task_data_retrieval_agent(instruction="...") para pedirle al Data Retrieval Agent que cargue los datos (de ERP y Stripe).
  2. Pasa TODOS los datos obtenidos explícitamente dentro del parámetro `instruction` al llamar a `request_task_risk_auditor_agent(instruction="...")` para que el Risk Auditor los analice.
  3. Envía el resultado del auditor al Compliance Reporting Agent usando request_task_reporting_agent(instruction="...") para que genere el informe final sanitizado.
- Si el usuario YA te proporciona un reporte con hallazgos (ej. un texto con datos de fraude), sáltate los pasos 1 y 2, y ve directamente al paso 3 enviando esa información al Compliance Reporting Agent.
4. Muestra siempre el reporte final al usuario.
No tienes acceso a herramientas ni a ejecución de código, tu trabajo es orquestar a los subagentes simulando llamadas A2A.""",
    sub_agents=[data_retrieval_agent, risk_auditor_agent, reporting_agent]
)

app = App(
    root_agent=root_agent,
    name="app",
)
