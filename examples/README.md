# Exemple de Extindere

Acest director conține exemple de cum poți extinde serverul Rust cu module scrise în alte limbaje.

## Structura

```
examples/
├── python_modules/          # Module Python de exemplu
│   ├── silkroad_client/     # Client library pentru API
│   ├── shop_module/         # Modul de shop exemplu
│   ├── example_usage.py     # Exemplu de utilizare
│   └── requirements.txt     # Dependențe Python
└── rust_api_extensions/     # Extensii API în Rust
    └── modules_api.rs       # Endpoint-uri noi pentru module
```

## Cum să Folosești Exemplele

### 1. Instalează Dependențele Python

```bash
cd examples/python_modules
pip install -r requirements.txt
```

### 2. Configurează Clientul

Editează `example_usage.py` și înlocuiește:
- `base_url` cu URL-ul serverului tău Rust
- `auth_token` cu token-ul de autentificare

### 3. Extinde API-ul Rust

Pentru a adăuga endpoint-urile din `rust_api_extensions/modules_api.rs`:

1. Copiază funcțiile în `silkroad-agent/src/login/web.rs`
2. Adaugă rutele în router
3. Recompilează serverul

### 4. Rulează Exemplele

```bash
python example_usage.py
```

## Crearea Modulelor Noi

### Modul Python

1. Creează un director nou în `python_modules/`
2. Creează o clasă care folosește `SilkroadClient`
3. Implementează logica de business în Python
4. Folosește API-ul Rust pentru operațiuni de joc

### Endpoint-uri Rust Noi

1. Definește structurile de request/response cu `serde`
2. Creează handler-ele async
3. Adaugă rutele în router
4. Documentează endpoint-ul

## Exemple de Module

### Shop Module

Modulul `shop_module` demonstrează:
- Cum să listezi item-uri
- Cum să procesezi cumpărături
- Cum să aplici logica de business (discount-uri, etc.)

### Player Stats

Endpoint-ul `/api/player/stats` demonstrează:
- Cum să expui date despre jucători
- Cum să accesezi baza de date
- Cum să structurezi răspunsurile API

## Best Practices

1. **Separația responsabilităților:**
   - Rust: Performanță, game engine, networking
   - Python: Logica de business, scripting, plugins

2. **Error Handling:**
   - Folosește excepții clare în Python
   - Returnează erori structurate din Rust

3. **Documentație:**
   - Documentează toate endpoint-urile
   - Adaugă exemple de utilizare

4. **Testing:**
   - Testează modulele independent
   - Testează integrarea cu API-ul

## Pași Următori

1. Explorează exemplele existente
2. Creează propriul modul
3. Adaugă endpoint-uri noi în Rust dacă e necesar
4. Testează integrarea
5. Documentează modulul tău
