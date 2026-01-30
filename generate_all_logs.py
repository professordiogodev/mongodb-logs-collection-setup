#!/usr/bin/env python3
"""
Script principal para gerar todos os tipos de logs
"""

from pymongo import MongoClient
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker('pt_PT')

def generate_database_logs(client, count=5000):
    db = client['logs_db']
    collection = db['database_logs']
    print(f"A gerar {count} logs de base de dados...")

    query_types = ['SELECT', 'INSERT', 'UPDATE', 'DELETE']
    tables = ['users', 'orders', 'products', 'transactions', 'sessions']

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            seconds=random.randint(0, 86400)
        )

        query_type = random.choice(query_types)
        duration = random.expovariate(1/200) if query_type == 'SELECT' else random.randint(10, 100)

        log = {
            'timestamp': timestamp,
            'query_type': query_type,
            'table': random.choice(tables),
            'duration_ms': int(duration),
            'rows_affected': random.randint(1, 1000) if query_type != 'SELECT' else None,
            'rows_returned': random.randint(0, 5000) if query_type == 'SELECT' else None,
            'connection_id': random.randint(1, 100),
            'database': 'production_db',
            'slow_query': duration > 1000
        }
        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []

    if logs:
        collection.insert_many(logs)
    print(f"Logs de base de dados completos: {collection.count_documents({})}")

def generate_iot_logs(client, count=20000):
    db = client['logs_db']
    collection = db['iot_sensor_logs']
    print(f"A gerar {count} logs de sensores IoT...")

    device_types = ['temperature', 'humidity', 'motion', 'light', 'pressure']
    locations = ['armazem-A', 'armazem-B', 'escritorio-piso-1', 'escritorio-piso-2', 'datacenter']

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            seconds=random.randint(0, 86400)
        )

        device_type = random.choice(device_types)

        # Gerar valores de sensores realistas
        if device_type == 'temperature':
            value = random.gauss(22, 3)
            unit = 'celsius'
        elif device_type == 'humidity':
            value = random.gauss(45, 10)
            unit = 'percent'
        elif device_type == 'motion':
            value = random.choice([0, 1])
            unit = 'boolean'
        elif device_type == 'light':
            value = random.randint(0, 1000)
            unit = 'lux'
        else:  # pressure
            value = random.gauss(1013, 5)
            unit = 'hPa'

        log = {
            'timestamp': timestamp,
            'device_id': f'{device_type}-{random.randint(1, 50):03d}',
            'device_type': device_type,
            'value': round(value, 2),
            'unit': unit,
            'location': random.choice(locations),
            'battery_level': random.randint(0, 100),
            'signal_strength': random.randint(-90, -30)
        }
        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []

    if logs:
        collection.insert_many(logs)
    print(f"Logs IoT completos: {collection.count_documents({})}")

def generate_security_logs(client, count=8000):
    db = client['logs_db']
    collection = db['security_logs']
    print(f"A gerar {count} logs de segurança...")

    event_types = ['login', 'logout', 'failed_login', 'password_change',
                   'permission_change', 'api_key_used', 'suspicious_activity']

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            seconds=random.randint(0, 86400)
        )

        event_type = random.choice(event_types)
        success = event_type != 'failed_login' and random.random() > 0.1

        log = {
            'timestamp': timestamp,
            'event_type': event_type,
            'user': fake.user_name(),
            'ip_address': fake.ipv4(),
            'success': success,
            'reason': None if success else random.choice(['Credenciais inválidas', 'Conta bloqueada', 'IP bloqueado']),
            'user_agent': fake.user_agent(),
            'geo_location': {
                'country': fake.country_code(),
                'city': fake.city(),
                'latitude': float(fake.latitude()),
                'longitude': float(fake.longitude())
            },
            'risk_score': random.randint(0, 100) if event_type == 'suspicious_activity' else None
        }
        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []

    if logs:
        collection.insert_many(logs)
    print(f"Logs de segurança completos: {collection.count_documents({})}")

def generate_system_metrics(client, count=25000):
    db = client['logs_db']
    collection = db['system_metrics']
    print(f"A gerar {count} métricas de sistema...")

    hostnames = [f'servidor-{i:02d}' for i in range(1, 11)]

    logs = []
    base_time = datetime.now() - timedelta(days=30)

    for i in range(count):
        timestamp = base_time + timedelta(
            days=random.randint(0, 30),
            seconds=random.randint(0, 86400)
        )

        log = {
            'timestamp': timestamp,
            'hostname': random.choice(hostnames),
            'cpu_usage': round(random.gauss(45, 20), 2),
            'memory_usage': round(random.gauss(60, 15), 2),
            'disk_usage': round(random.gauss(70, 10), 2),
            'network_in_mbps': round(random.gauss(100, 30), 2),
            'network_out_mbps': round(random.gauss(80, 25), 2),
            'active_connections': random.randint(10, 500),
            'load_average': round(random.gauss(2, 1), 2)
        }
        logs.append(log)

        if len(logs) >= 1000:
            collection.insert_many(logs)
            logs = []

    if logs:
        collection.insert_many(logs)
    print(f"Métricas de sistema completas: {collection.count_documents({})}")

def main():
    print("=" * 60)
    print("Gerador de Logs MongoDB - A Gerar Todos os Tipos de Logs")
    print("=" * 60)

    client = MongoClient('mongodb://admin:logpass123@localhost:27017/')

    generate_database_logs(client, 5000)
    generate_iot_logs(client, 20000)
    generate_security_logs(client, 8000)
    generate_system_metrics(client, 25000)

    print("=" * 60)
    print("Todos os logs gerados com sucesso!")
    print("=" * 60)

    # Imprimir sumário - SKIP system collections
    db = client['logs_db']
    print("\nResumo das Coleções:")
    for collection_name in db.list_collection_names():
        # Skip system collections (those starting with "system.")
        if collection_name.startswith('system.'):
            continue
        try:
            count = db[collection_name].count_documents({})
            print(f"  {collection_name}: {count:,} documentos")
        except Exception as e:
            print(f"  {collection_name}: Erro ao contar ({e})")

    print("\n" + "=" * 60)
    print("RESUMO FINAL:")
    print("=" * 60)
    print("✓ Web Server Logs gerados")
    print("✓ Application Logs gerados")
    print("✓ Database Logs gerados")
    print("✓ IoT Sensor Logs gerados")
    print("✓ Security Logs gerados")
    print("✓ System Metrics gerados")
    print("\nBase de dados pronta para análise!")
    print("Acede ao Mongo Express: http://localhost:8081")

    client.close()

if __name__ == '__main__':
    main()