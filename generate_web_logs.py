#!/usr/bin/env python3
"""
Gerar logs de acesso de servidores web realistas
"""

from pymongo import MongoClient
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('pt_PT')

def generate_web_logs(count=10000):
    client = MongoClient('mongodb://admin:logpass123@localhost:27017/')
    db = client['logs_db']
    collection = db['web_server_logs']

    print(f"A gerar {count} logs de servidor web...")

    # Métodos HTTP e códigos de estado realistas
    methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']
    method_weights = [70, 15, 8, 5, 2]  # GET é mais comum

    status_codes = [200, 201, 204, 301, 302, 400, 401, 403, 404, 500, 502, 503]
    status_weights = [60, 5, 3, 3, 2, 5, 3, 2, 10, 3, 2, 2]

    endpoints = [
        '/api/users', '/api/products', '/api/orders', '/api/auth/login',
        '/api/auth/logout', '/api/search', '/api/analytics', '/health',
        '/static/js/app.js', '/static/css/style.css', '/images/logo.png'
    ]

    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X)',
        'Mozilla/5.0 (Linux; Android 11; SM-G991B)',
    ]

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        # Criar distribuição de tempo (mais logs durante horário laboral)
        hour_offset = random.gauss(12, 4) % 24
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            hours=int(hour_offset),
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59)
        )

        method = random.choices(methods, weights=method_weights)[0]
        status = random.choices(status_codes, weights=status_weights)[0]
        endpoint = random.choice(endpoints)

        # Tempo de resposta varia por endpoint e estado
        if status >= 500:
            response_time = random.randint(3000, 10000)
        elif status == 404:
            response_time = random.randint(50, 200)
        else:
            response_time = random.randint(100, 800)

        log = {
            'timestamp': timestamp,
            'client_ip': fake.ipv4(),
            'method': method,
            'endpoint': endpoint,
            'status_code': status,
            'response_time_ms': response_time,
            'bytes_sent': random.randint(200, 50000),
            'user_agent': random.choice(user_agents),
            'referrer': fake.url() if random.random() > 0.3 else None,
            'server_id': f'web-{random.randint(1, 5):02d}'
        }

        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []
            print(f"Inseridos {i+1}/{count} logs...")

    if logs:
        collection.insert_many(logs)

    print(f"Geração de logs de servidor web completa! Total: {collection.count_documents({})}")
    client.close()

if __name__ == '__main__':
    generate_web_logs(10000)
