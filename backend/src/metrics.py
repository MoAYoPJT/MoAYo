"""
Prometheus metrics configuration for the backend
"""
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Request, Response
import time

# Request metrics
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status_code']
)

REQUEST_DURATION = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint']
)

# Database metrics
DB_CONNECTIONS = Gauge(
    'db_connections_active',
    'Number of active database connections'
)

# Business metrics
ACTIVE_USERS = Gauge(
    'active_users_total',
    'Number of active users'
)

REGISTERED_USERS = Counter(
    'users_registered_total',
    'Total number of registered users'
)

LOGIN_ATTEMPTS = Counter(
    'login_attempts_total',
    'Total login attempts',
    ['status']  # success, failed
)

# System metrics
MEMORY_USAGE = Gauge(
    'memory_usage_bytes',
    'Memory usage in bytes'
)

CPU_USAGE = Gauge(
    'cpu_usage_percent',
    'CPU usage percentage'
)

def record_request(method: str, endpoint: str, status_code: int, duration: float):
    """Record a request metrics"""
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, status_code=status_code).inc()
    REQUEST_DURATION.labels(method=method, endpoint=endpoint).observe(duration)

def update_db_connections(count: int):
    """Update database connection count"""
    DB_CONNECTIONS.set(count)

def update_active_users(count: int):
    """Update active user count"""
    ACTIVE_USERS.set(count)

def record_user_registration():
    """Record a new user registration"""
    REGISTERED_USERS.inc()

def record_login_attempt(success: bool):
    """Record a login attempt"""
    status = "success" if success else "failed"
    LOGIN_ATTEMPTS.labels(status=status).inc()

def update_system_metrics(memory_bytes: int, cpu_percent: float):
    """Update system metrics"""
    MEMORY_USAGE.set(memory_bytes)
    CPU_USAGE.set(cpu_percent)
