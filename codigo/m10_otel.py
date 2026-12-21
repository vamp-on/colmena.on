from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor

from claude_cliente import MODELO, preguntar, texto

proveedor = TracerProvider()
proveedor.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
trace.set_tracer_provider(proveedor)
tracer = trace.get_tracer("curso.agente")

with tracer.start_as_current_span("agente") as padre:
    padre.set_attribute("pregunta.largo", 24)  # el largo, no el texto: puede traer datos privados
    with tracer.start_as_current_span("llamada_modelo") as hijo:
        r = preguntar([{"role": "user", "content": "Di una palabra amable."}])
        hijo.set_attribute("modelo", MODELO)
        hijo.set_attribute("tokens.entrada", r.usage.input_tokens)
        hijo.set_attribute("tokens.salida", r.usage.output_tokens)
    print(texto(r))
