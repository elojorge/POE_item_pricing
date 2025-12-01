import webbrowser
import time

# URL gerada pela API
url = "https://www.pathofexile.com/trade2/search/poe2/Rise%20of%20the%20Abyssal/pJVML945S0"

print("=" * 70)
print("TESTE DE VERIFICAÇÃO DA URL")
print("=" * 70)
print(f"\n🔗 URL: {url}")
print("\n📋 Abrindo navegador...")
print("\n⚠️  IMPORTANTE:")
print("   - Verifique se abre no site do PoE2 (não PoE1)")
print("   - Verifique se mostra resultados do Scold's Bridle")
print("   - Verifique se há 24 itens listados")
print("\n🌐 Abrindo em 3 segundos...")

time.sleep(3)
webbrowser.open(url)

print("✅ Navegador aberto!")
print("\n" + "=" * 70)
print("RESPONDA:")
print("1. A página abriu no PoE2 ou PoE1?")
print("2. Mostra resultados do Scold's Bridle?")
print("3. Quantos itens apareceram?")
print("=" * 70)
