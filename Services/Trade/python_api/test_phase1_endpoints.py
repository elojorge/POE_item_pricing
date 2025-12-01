import cloudscraper
import json

scraper = cloudscraper.create_scraper(
    browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
)

print("="*70)
print("FASE 1: TESTANDO ENDPOINTS DE DADOS ESTÁTICOS DO POE2 TRADE")
print("="*70)

endpoints = [
    {
        "name": "Leagues (PoE2)",
        "url": "https://www.pathofexile.com/api/trade2/data/leagues",
        "desc": "Lista de leagues disponíveis no PoE2"
    },
    {
        "name": "Stats (PoE2)",
        "url": "https://www.pathofexile.com/api/trade2/data/stats",
        "desc": "IDs de todas as mods pesquisáveis"
    },
    {
        "name": "Items (PoE2)",
        "url": "https://www.pathofexile.com/api/trade2/data/items",
        "desc": "Categorias e nomes de itens base"
    },
    {
        "name": "Filters (PoE2)",
        "url": "https://www.pathofexile.com/api/trade2/data/filters",
        "desc": "Filtros especiais disponíveis"
    },
    {
        "name": "Static (PoE2)",
        "url": "https://www.pathofexile.com/api/trade2/data/static",
        "desc": "Recursos estáticos (ícones, categorias)"
    }
]

for endpoint in endpoints:
    print(f"\n{'='*70}")
    print(f"📋 {endpoint['name']}")
    print(f"🔗 {endpoint['url']}")
    print(f"📝 {endpoint['desc']}")
    print(f"{'='*70}")
    
    try:
        response = scraper.get(endpoint['url'], timeout=10)
        
        print(f"✅ Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            if "result" in data:
                print(f"✅ Resultados: {len(data['result'])} items")
                
                if len(data['result']) > 0:
                    print(f"\n📄 Primeiros 3 resultados:")
                    for i, item in enumerate(data['result'][:3]):
                        print(f"   {i+1}. {json.dumps(item, indent=6)}")
            else:
                print(f"✅ Resposta: {json.dumps(data, indent=2)[:300]}...")
        else:
            print(f"❌ Erro: {response.text[:200]}")
    
    except Exception as e:
        print(f"❌ Exceção: {e}")

print(f"\n{'='*70}")
print("FASE 1 CONCLUÍDA")
print("="*70)
