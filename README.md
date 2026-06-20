# FinGuard Orchestrator

FinGuard Orchestrator es un sistema multi-agente diseñado bajo principios de desarrollo Zero-Trust y ejecución dirigida por comportamiento, construido sobre el framework Google Agent Development Kit (ADK).

El sistema se encarga de auditar discrepancias financieras y prevenir fraudes cruzando información de distintas fuentes de manera segura y modular.

## Arquitectura Multi-Agente

El proyecto utiliza un enfoque de delegación A2A (Agent-to-Agent) con la siguiente estructura:

1. **Financial Conductor Agent (Root Agent):** Orquestador principal que recibe intenciones en lenguaje natural y coordina a los sub-agentes.
2. **Data Retrieval Agent:** Especialista en extraer información simulada de libros contables (ERP Spanner Graph) y transacciones (Stripe Billing).
3. **Risk & Compliance Auditor Agent:** Analista que ejecuta scripts estadísticos en un entorno aislado (sandbox) para identificar discrepancias financieras.
4. **Compliance Reporting Agent:** Generador de reportes formales que sanitiza la información sensible (PII) antes de presentarla al usuario final.

## Características

* **Evaluación Automatizada:** Cuenta con una suite de pruebas para evaluar el routing, sandbox enforcement, y pii_redaction mediante `google-agents-cli eval`.
* **Zero-Trust:** El acceso a los datos está segmentado; los agentes analíticos no tienen acceso directo a las fuentes de datos.
* **Trazabilidad:** Integración total con telemetría para evaluar cada paso del razonamiento del modelo.

## Instalación y Ejecución Local

Asegúrate de tener instalado [uv](https://docs.astral.sh/uv/getting-started/installation/) y la herramienta [google-agents-cli](https://pypi.org/project/google-agents-cli/).

1. **Instalar dependencias:**
   ```bash
   agents-cli install
   ```
2. **Iniciar el servidor local (Playground):**
   ```bash
   agents-cli playground
   ```

## Evaluaciones (Evals)

Para ejecutar la suite de pruebas y evaluar el comportamiento de los agentes contra el dataset configurado:

```bash
google-agents-cli eval run --dataset tests/eval_cases.json
```

Las trazas y resultados en HTML se guardarán automáticamente en la carpeta `artifacts/`.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.
