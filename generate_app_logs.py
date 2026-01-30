#!/usr/bin/env python3
"""
Gerar logs de aplicação realistas com vários níveis de severidade
"""

from pymongo import MongoClient
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('pt_PT')

def generate_app_logs(count=15000):
    client = MongoClient('mongodb://admin:logpass123@localhost:27017/')
    db = client['logs_db']
    collection = db['application_logs']

    print(f"A gerar {count} logs de aplicação...")

    levels = ['DEBUG', 'INFO', 'WARN', 'ERROR', 'FATAL']
    level_weights = [30, 50, 12, 7, 1]

    services = ['auth-service', 'payment-service', 'notification-service',
                'user-service', 'order-service', 'inventory-service']

    error_messages = [
        'Timeout de ligação à base de dados',
        'Exceção de ponteiro nulo no handler',
        'Falha ao fazer parse do pedido JSON',
        'Token de autenticação inválido',
        'Limite de taxa excedido',
        'Chamada à API externa falhou',
        'Erro de memória insuficiente',
        'Deadlock detetado na transação'
    ]

    info_messages = [
        'Pedido processado com sucesso',
        'Cache invalidada',
        'Sessão de utilizador criada',
        'Configuração recarregada',
        'Tarefa agendada concluída'
    ]

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
            seconds=random.randint(0, 59),
            milliseconds=random.randint(0, 999)
        )

        level = random.choices(levels, weights=level_weights)[0]
        service = random.choice(services)

        if level in ['ERROR', 'FATAL']:
            message = random.choice(error_messages)
            stack_trace = [
                f"em {fake.word()}.{fake.word()}(linha {random.randint(1, 500)})"
                for _ in range(random.randint(3, 8))
            ]
        else:
            message = random.choice(info_messages)
            stack_trace = None

        log = {
            'timestamp': timestamp,
            'level': level,
            'service': service,
            'message': message,
            'thread': f'thread-{random.randint(1, 20)}',
            'request_id': fake.uuid4(),
            'user_id': fake.uuid4() if random.random() > 0.3 else None,
            'duration_ms': random.randint(1, 5000) if level != 'DEBUG' else None,
            'stack_trace': stack_trace,
            'metadata': {
                'environment': random.choice(['production', 'staging', 'development']),
                'version': f'{random.randint(1,3)}.{random.randint(0,9)}.{random.randint(0,20)}',
                'host': f'{service}-{random.randint(1, 10):02d}'
            }
        }

        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []
            print(f"Inseridos {i+1}/{count} logs...")

    if logs:
        collection.insert_many(logs)

    print(f"Geração de logs de aplicação completa! Total: {collection.count_documents({})}")
    client.close()

if __name__ == '__main__':
    generate_app_logs(15000)
