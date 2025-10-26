# Autonomous Factory - LangGraph + GitHub Orchestrator (No-Mail Edition)

Bu repo, kullanıcı tarafından sağlanan `workflow.json`'u okuyarak LangGraph tabanlı bir orchestrator ile
adım adım AI ajanlarını çalıştıran örnek bir projedir.

**Özellikler**
- Mail yok: ajanlar kararsızlık durumunda kendi kararlarını alır (auto-resolve).
- GitHub commit & CI/CD tetikleme desteği.
- DevOpsAgent örneği Vercel deploy komutlarını çalıştırır.

**Kullanım**
1. `.env` dosyasını doldurun (örnek `.env.example` mevcut).
2. `pip install -r requirements.txt`
3. `python main.py` çalıştırın.
