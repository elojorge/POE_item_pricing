"""
Simula exatamente o que o C# faz quando chama o wrapper Python
"""
import sys
import json
from trade_client import PoE2TradeClient
from models import Item

# Simula o item Scold's Bridle como o C# passa
item_json = {
    "Name": "Scold's Bridle",
    "BaseType": "Jade Tiara",
    "ItemLevel": 82,
    "Rarity": "Unique",
    "IsIdentified": True
}

print("=" * 70)
print("SIMULAÇÃO C# → PYTHON")
print("=" * 70)
print(f"\n📦 Item recebido do C#:")
print(json.dumps(item_json, indent=2))

# Cria item object
item = Item(
    name=item_json.get("Name"),
    base_type=item_json.get("BaseType"),
    item_level=item_json.get("ItemLevel"),
    rarity=item_json.get("Rarity")
)

# Cria cliente
client = PoE2TradeClient()
print("\n🔧 Cliente criado")

# Faz a busca
print("\n🔍 Buscando no Trade API...")
result = client.search(item)

if result:
    print("\n✅ SUCESSO!")
    print(f"   Search ID: {result.id}")
    print(f"   Total: {result.total}")
    print(f"   Results: {len(result.result)}")
    print(f"\n🔗 URL que seria aberta:")
    print(f"   {result.url}")
    
    # Testa abrir no navegador
    print("\n" + "=" * 70)
    print("TESTE: Abrindo URL no navegador...")
    print("=" * 70)
    
    import webbrowser
    import time
    time.sleep(2)
    webbrowser.open(result.url)
    
    print("\n✅ Navegador aberto!")
    print("\n📋 Verifique se:")
    print("   1. Abriu no site PoE2")
    print("   2. Mostra resultados do Scold's Bridle")
    print("   3. Lista os itens encontrados")
else:
    print("\n❌ FALHOU!")
    print("   Nenhum resultado retornado")

print("\n" + "=" * 70)
