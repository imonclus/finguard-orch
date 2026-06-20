# AGENTS.md - Configuración del Ecosistema FinGuard Orchestrator

## Descripción General
FinGuard Orchestrator es un sistema multi-agente diseñado bajo principios de desarrollo Zero-Trust y ejecución dirigida por comportamiento. El sistema fragmenta la ventana de contexto para mitigar la ilusión de atención y el desbordamiento de tokens mediante el uso de agentes especialistas interactuando vía el protocolo A2A.

## Definición de Agentes

### 1. Financial Conductor Agent (Orquestador)
* **Rol:** Conductor principal del flujo y gestor de la interfaz de usuario.
* **Modelo:** Gemini 1.5 Pro (Optimizado para razonamiento complejo y planeación).
* **Responsabilidades:**
  * Recibir la intención en lenguaje natural.
  * Generar un árbol de decisiones/plan probabilístico.
  * Delegar subtareas mediante llamadas A2A directas.
  * Consolidar las respuestas finales resguardando la higiene del contexto.
* **Restricciones:** No tiene acceso directo a herramientas MCP ni a entornos de ejecución de código.

### 2. Data Retrieval Agent
* **Rol:** Extractor de información y puente de interoperabilidad.
* **Modelo:** Gemini 1.5 Flash (Optimizado para latencia baja y Tool Calling estructurado).
* **Responsabilidades:**
  * Interactuar exclusivamente con los servidores Model Context Protocol (MCP).
  * Consultar libros contables a través del `ERP Spanner Graph MCP Server`.
  * Extraer transacciones vivas mediante el `Stripe Billing MCP Server`.
* **Herramientas Conectadas:** `mcp://erp-spanner-graph/query`, `mcp://stripe-billing/get_transactions`

### 3. Risk & Compliance Auditor Agent
* **Rol:** Analista algorítmico aislado.
* **Modelo:** Gemini 1.5 Pro (Configurado en modo estricto de temperatura 0.0).
* **Responsabilidades:**
  * Consumir los datos limpios provistos por el Data Agent.
  * Ejecutar scripts estadísticos dentro del **Antigravity CLI Sandbox**.
  * Identificar anomalías, discrepancias de centavos y alertas de fraude fiscal.
* **Habilidades Instaladas:** `skills/detect-anomalies`

### 4. Compliance Reporting Agent
* **Rol:** Generador de salidas formalizadas y auditor de seguridad de salida.
* **Modelo:** Gemini 1.5 Flash.
* **Responsabilidades:**
  * Transformar hallazgos analíticos en reportes ejecutivos e informes regulatorios oficiales.
  * Filtrar cualquier Dato de Identificación Personal (PII) o credencial expuesta mediante tokens de sanitización.

## Protocolo de Comunicación (A2A Flow)
1. Usuario -> [Intención] -> Financial Conductor
2. Financial Conductor -> [A2A Request: Cargar Datos] -> Data Retrieval Agent
3. Data Retrieval Agent -> [MCP Call] -> Bases de datos externas -> Regresa Datos Estructurados
4. Financial Conductor -> [A2A Request: Analizar] -> Risk & Compliance Agent
5. Risk & Compliance Agent -> [Genera Código] -> Antigravity Sandbox -> Retorna Anomalías Estadísticas
6. Financial Conductor -> [A2A Request: Formatear] -> Compliance Reporting Agent -> Reporte Sanitizado Final