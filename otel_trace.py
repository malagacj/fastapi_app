"""Module to test opentelemetry in a simple manner"""

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import \
    OTLPSpanExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

from config import settings


# Configure OpenTelemetry
resource = Resource.create({SERVICE_NAME: settings.app_name})
provider = TracerProvider(resource=resource)
trace.set_tracer_provider(provider)

# Add otlp exporter to see traces
otlp_exporter = OTLPSpanExporter(endpoint=settings.otel_collector_url, insecure=True)
span_processor = BatchSpanProcessor(otlp_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)
