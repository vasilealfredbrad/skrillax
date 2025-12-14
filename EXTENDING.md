# Ghid de Extindere - Folosind Rust ca API și Python pentru Module

Acest ghid explică cum poți folosi proiectul Rust ca bază (API) și să extinzi funcționalitatea cu module scrise în Python sau alte limbaje mai simple.

## Arhitectura Propusă

```
┌─────────────────────────────────────────┐
│   Module Python/JavaScript/etc.        │
│   (Logica de business, plugins)        │
└──────────────┬──────────────────────────┘
               │ HTTP REST API
               │ WebSocket (opțional)
┌──────────────▼──────────────────────────┐
│   Server Rust (silkroad-agent)          │
│   - API HTTP (Axum)                     │
│   - Game Logic Core                     │
│   - Database                            │
└─────────────────────────────────────────┘
```

## Opțiuni de Integrare

### 1. REST API (Recomandat pentru început)

Serverul Rust deja expune un API HTTP folosind Axum. Poți extinde acest API cu endpoint-uri noi.

**Avantaje:**
- Simplu de implementat
- Compatibil cu orice limbaj (Python, JavaScript, Go, etc.)
- Ușor de testat și debugat
- Separare clară între logica de business și game engine

**Dezavantaje:**
- Overhead de HTTP pentru operațiuni frecvente
- Nu e ideal pentru evenimente în timp real

### 2. WebSocket (Pentru evenimente în timp real)

Poți adăuga suport WebSocket pentru notificări și evenimente live.

**Avantaje:**
- Comunicare bidirecțională
- Ideal pentru chat, notificări, updates live
- Conexiune persistentă

**Dezavantaje:**
- Mai complex de implementat
- Necesită gestionare de conexiuni

### 3. gRPC (Pentru performanță maximă)

Pentru performanță maximă, poți folosi gRPC.

**Avantaje:**
- Performanță excelentă
- Type-safe
- Streaming support

**Dezavantaje:**
- Mai complex de setat
- Necesită definirea schemelor în `.proto`

## Cum să Extinzi API-ul Rust

### Pasul 1: Adaugă Endpoint-uri Noi

Editează `silkroad-agent/src/login/web.rs` pentru a adăuga endpoint-uri noi:

```rust
// Exemplu: Adăugare endpoint pentru statistici jucători
async fn handle_player_stats(
    State(pool): State<PgPool>,
    Json(request): Json<PlayerStatsRequest>,
) -> Json<PlayerStatsResponse> {
    // Logica ta aici
    Json(PlayerStatsResponse { /* ... */ })
}

// Apoi adaugă ruta în router:
let router = Router::new()
    .route("/status", get(handle_capacity))
    .route("/request", post(handle_spot_request))
    .route("/api/player/stats", post(handle_player_stats)) // NOU
    .with_state(state);
```

### Pasul 2: Expune Resursele Bevy ECS

Pentru a accesa datele din joc (jucători, entități, etc.), poți:

1. **Folosi un canal de comunicare** între sistemul Bevy și API-ul HTTP
2. **Accesa direct baza de date** pentru date persistente
3. **Folosi un sistem de mesaje** pentru a trimite comenzi către sistemul de joc

### Pasul 3: Creează Module în Python

Vezi exemplele din `examples/python_modules/` pentru module Python care interacționează cu API-ul.

## Structura Recomandată pentru Module

```
modules/
├── python/
│   ├── silkroad_client/      # Client library pentru API
│   ├── modules/
│   │   ├── shop/             # Modul pentru shop
│   │   ├── quests/           # Modul pentru quest-uri
│   │   ├── events/           # Modul pentru evenimente
│   │   └── admin/            # Modul pentru administrare
│   └── requirements.txt
└── rust/
    └── api/                   # Extensii API în Rust
        └── modules.rs         # Endpoint-uri pentru module
```

## Exemple de Module

Vezi directoarele:
- `examples/python_modules/` - Module Python de exemplu
- `examples/rust_api_extensions/` - Extensii API în Rust

## Best Practices

1. **Separația responsabilităților:**
   - Rust: Game engine, networking, performanță critică
   - Python: Logica de business, plugins, scripting

2. **Autentificare și Securitate:**
   - Folosește token-uri pentru autentificare API
   - Validează toate input-urile
   - Limitează rate-ul de request-uri

3. **Error Handling:**
   - Returnează erori clare și structurate
   - Folosește HTTP status codes corecte
   - Loghează erorile pentru debugging

4. **Documentație API:**
   - Documentează toate endpoint-urile
   - Folosește OpenAPI/Swagger pentru documentație automată

## Pași Următori

1. Citește exemplele din `examples/`
2. Extinde API-ul Rust cu endpoint-uri noi
3. Creează module Python care folosesc aceste endpoint-uri
4. Testează integrarea
5. Documentează modulele tale

## Resurse

- [Axum Documentation](https://docs.rs/axum/)
- [Python Requests Library](https://requests.readthedocs.io/)
- [FastAPI pentru microservicii Python](https://fastapi.tiangolo.com/)
