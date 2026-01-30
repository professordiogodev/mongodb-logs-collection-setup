#!/usr/bin/env python3

from pymongo import MongoClient
from datetime import datetime, timedelta

client = MongoClient('mongodb://admin:logpass123@localhost:27017/')
db = client['logs_db']

print("Relatório de Verificação da Base de Dados de Logs")
print("=" * 60)

for collection_name in sorted(db.list_collection_names()):
    # Skip system collections
    if collection_name.startswith('system.'):
        continue
    
    collection = db[collection_name]
    
    try:
        count = collection.count_documents({})

        print(f"\n{collection_name}:")
        print(f"  Total de documentos: {count:,}")

        if count > 0:
            # Obter intervalo de datas
            try:
                oldest = collection.find_one(sort=[('timestamp', 1)])
                newest = collection.find_one(sort=[('timestamp', -1)])

                if oldest and newest and 'timestamp' in oldest and 'timestamp' in newest:
                    print(f"  Intervalo de datas: {oldest['timestamp']} a {newest['timestamp']}")
            except Exception as e:
                print(f"  Intervalo de datas: Não disponível")

            # Documento de exemplo
            sample = collection.find_one()
            if sample:
                print(f"  Chaves de exemplo: {', '.join(sample.keys())}")
    
    except Exception as e:
        print(f"\n{collection_name}:")
        print(f"  Erro ao processar: {e}")

print("\n" + "=" * 60)
print("\nRESUMO:")
print("=" * 60)

# Summary of main collections
main_collections = [
    'web_server_logs',
    'application_logs', 
    'database_logs',
    'iot_sensor_logs',
    'security_logs',
    'system_metrics'
]

total_docs = 0
for coll_name in main_collections:
    if coll_name in db.list_collection_names():
        count = db[coll_name].count_documents({})
        total_docs += count
        print(f"✓ {coll_name}: {count:,} documentos")

print(f"\nTotal de documentos de logs: {total_docs:,}")
print(f"Base de dados: logs_db")
print(f"Acesso via Mongo Express: http://localhost:8081")

client.close()