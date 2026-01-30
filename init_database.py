#!/usr/bin/env python3
"""
Inicializar base de dados MongoDB com coleções e índices para armazenamento de logs
"""

from pymongo import MongoClient, ASCENDING, DESCENDING, IndexModel
from datetime import datetime

def init_database():
    # Conectar ao MongoDB
    client = MongoClient('mongodb://admin:logpass123@localhost:27017/')
    db = client['logs_db']

    print("A inicializar coleções de logs MongoDB...")

    # 1. Web Server Logs
    print("A criar coleção web_server_logs...")
    if 'web_server_logs' not in db.list_collection_names():
        db.create_collection('web_server_logs')

    web_indexes = [
        IndexModel([('timestamp', DESCENDING)]),
        IndexModel([('status_code', ASCENDING)]),
        IndexModel([('client_ip', ASCENDING)]),
        IndexModel([('timestamp', DESCENDING), ('status_code', ASCENDING)]),
    ]
    db.web_server_logs.create_indexes(web_indexes)

    # 2. Application Logs
    print("A criar coleção application_logs...")
    if 'application_logs' not in db.list_collection_names():
        db.create_collection('application_logs')

    app_indexes = [
        IndexModel([('timestamp', DESCENDING)]),
        IndexModel([('level', ASCENDING)]),
        IndexModel([('service', ASCENDING)]),
        IndexModel([('timestamp', DESCENDING), ('level', ASCENDING)]),
    ]
    db.application_logs.create_indexes(app_indexes)

    # 3. Database Logs
    print("A criar coleção database_logs...")
    if 'database_logs' not in db.list_collection_names():
        db.create_collection('database_logs')

    db_indexes = [
        IndexModel([('timestamp', DESCENDING)]),
        IndexModel([('query_type', ASCENDING)]),
        IndexModel([('duration_ms', DESCENDING)]),
    ]
    db.database_logs.create_indexes(db_indexes)

    # 4. IoT Sensor Logs
    print("A criar coleção iot_sensor_logs...")
    if 'iot_sensor_logs' not in db.list_collection_names():
        # Usar coleção time-series para dados IoT (MongoDB 5.0+)
        db.create_collection(
            'iot_sensor_logs',
            timeseries={
                'timeField': 'timestamp',
                'metaField': 'device_id',
                'granularity': 'seconds'
            }
        )

    # 5. Security Logs
    print("A criar coleção security_logs...")
    if 'security_logs' not in db.list_collection_names():
        db.create_collection('security_logs')

    sec_indexes = [
        IndexModel([('timestamp', DESCENDING)]),
        IndexModel([('event_type', ASCENDING)]),
        IndexModel([('user', ASCENDING)]),
        IndexModel([('success', ASCENDING)]),
    ]
    db.security_logs.create_indexes(sec_indexes)

    # 6. System Metrics
    print("A criar coleção system_metrics...")
    if 'system_metrics' not in db.list_collection_names():
        db.create_collection(
            'system_metrics',
            timeseries={
                'timeField': 'timestamp',
                'metaField': 'hostname',
                'granularity': 'seconds'
            }
        )

    print("Inicialização da base de dados completa!")
    print(f"Coleções: {db.list_collection_names()}")

    client.close()

if __name__ == '__main__':
    init_database()
