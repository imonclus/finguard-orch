# SKILL.md - Habilidad de Detección de Anomalías Financieras (`detect-anomalies`)

## Resumen de la Habilidad
Esta habilidad encapsula las reglas de negocio procedimentales, lógicas y analíticas para auditar registros contables cruzados, identificar transacciones duplicadas o detectar desviaciones presupuestarias críticas.

## Configuración y Contexto de Ejecución
* **Aislamiento:** Obligatorio. Toda ejecución de código analítico derivado de esta habilidad DEBE correr dentro de un entorno aislado seguro (`antigravity sandbox exec`).
* **Presupuesto de Tokens (Token Budget):** Aislado y limitado a un máximo de 4,000 tokens por llamada iterativa.

## Reglas de Negocio Procedimentales
Para evaluar un conjunto de datos financieros, el agente debe seguir estrictamente este orden determinista:
1. **Validación de Integridad:** Verificar que los IDs de transacciones de Stripe coincidan sintácticamente con los registros de facturación interna del ERP.
2. **Auditoría de Desviación Base:** Marcar cualquier variación en los montos que supere el 0.05% (Discrepancia de centavos).
3. **Análisis de Frecuencia:** Identificar cargos duplicados idénticos procesados con una ventana menor a 120 segundos de diferencia.
4. **Clasificación de Riesgo:**
   * *Bajo:* Desviaciones menores de redondeo.
   * *Medio:* Transacciones sin ID de factura ERP correspondiente.
   * *Alto:* Patrones repetitivos de reembolsos forzados o montos que exceden el límite de gasto diario del centro de costos.

## Ejemplos de Comportamiento (Few-Shot Grounding)

### Entrada:
```json
{
  "transactions": [
    {"id": "ch_123", "amount": 100.50, "source": "Stripe"},
    {"id": "invoice_999", "amount": 100.00, "source": "ERP", "stripe_ref": "ch_123"}
  ]
}
Comportamiento Esperado (Salida de la Habilidad):
JSON
{
  "status": "ANOMALY_DETECTED",
  "risk_level": "MEDIUM",
  "reason": "Discrepancia de monto detectada para ID ch_123. Stripe reporta 100.50, ERP reporta 100.00. Diferencia de 0.50 excede el umbral tolerado del 0.05%."
}
