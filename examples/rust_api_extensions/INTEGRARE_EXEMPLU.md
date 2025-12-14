# Exemplu de Integrare - Adăugare Endpoint Nou

Acest ghid arată exact cum să adaugi un endpoint nou în serverul Rust existent.

## Pasul 1: Adaugă Structurile de Date

În `silkroad-agent/src/login/web.rs`, adaugă structurile pentru request/response:

```rust
use serde::{Deserialize, Serialize};

// Adaugă aceste structuri înainte de struct Settings
#[derive(Deserialize)]
struct PlayerInfoRequest {
    player_id: u32,
}

#[derive(Serialize)]
struct PlayerInfoResponse {
    player_id: u32,
    username: String,
    level: u8,
    online: bool,
}
```

## Pasul 2: Creează Handler-ul

Adaugă funcția handler după `handle_spot_request`:

```rust
async fn handle_player_info(
    State(pool): State<PgPool>,
    Json(request): Json<PlayerInfoRequest>,
) -> Json<PlayerInfoResponse> {
    // Aici poți accesa baza de date pentru a obține informații despre jucător
    // Pentru exemplu, folosim date mock:
    Json(PlayerInfoResponse {
        player_id: request.player_id,
        username: "TestPlayer".to_string(),
        level: 50,
        online: true,
    })
}
```

## Pasul 3: Adaugă Ruta în Router

Modifică funcția `run` în `WebServer::run`:

```rust
let router = Router::new()
    .route("/status", get(handle_capacity))
    .route("/request", post(handle_spot_request))
    .route("/api/player/info", post(handle_player_info))  // NOU
    .with_state(state);
```

## Pasul 4: Recompilează

```bash
cargo build --release
```

## Pasul 5: Testează cu Python

```python
from silkroad_client import SilkroadClient

client = SilkroadClient(
    base_url="http://localhost:15780",
    auth_token="your_token"
)

# Adaugă metoda în client.py:
# def get_player_info(self, player_id: int):
#     return self._request('POST', '/api/player/info', json={'player_id': player_id})

result = client.get_player_info(player_id=1)
print(result)
```

## Exemplu Complet Integrat

Iată cum ar arăta `web.rs` cu un endpoint nou adăugat:

```rust
// ... imports existente ...
use serde::{Deserialize, Serialize};

#[derive(Deserialize)]
struct PlayerInfoRequest {
    player_id: u32,
}

#[derive(Serialize)]
struct PlayerInfoResponse {
    player_id: u32,
    username: String,
    level: u8,
    online: bool,
}

// ... funcții existente ...

async fn handle_player_info(
    State(pool): State<PgPool>,
    Json(request): Json<PlayerInfoRequest>,
) -> Json<PlayerInfoResponse> {
    // Logica ta aici
    Json(PlayerInfoResponse {
        player_id: request.player_id,
        username: "TestPlayer".to_string(),
        level: 50,
        online: true,
    })
}

impl WebServer {
    pub async fn run(...) {
        // ... cod existent ...
        
        let router = Router::new()
            .route("/status", get(handle_capacity))
            .route("/request", post(handle_spot_request))
            .route("/api/player/info", post(handle_player_info))  // NOU
            .with_state(state);
        
        // ... restul codului ...
    }
}
```

## Accesarea Bazei de Date

Pentru a accesa date reale din baza de date:

```rust
async fn handle_player_info(
    State(pool): State<PgPool>,
    Json(request): Json<PlayerInfoRequest>,
) -> Result<Json<PlayerInfoResponse>, axum::http::StatusCode> {
    let result = sqlx::query_as!(
        PlayerInfoResponse,
        "SELECT player_id, username, level, online FROM players WHERE player_id = $1",
        request.player_id as i32
    )
    .fetch_optional(&pool)
    .await;
    
    match result {
        Ok(Some(player)) => Ok(Json(player)),
        Ok(None) => Err(axum::http::StatusCode::NOT_FOUND),
        Err(_) => Err(axum::http::StatusCode::INTERNAL_SERVER_ERROR),
    }
}
```

## Accesarea Sistemului Bevy ECS

Pentru a accesa date din sistemul de joc (Bevy), ai nevoie de un canal de comunicare:

```rust
use tokio::sync::mpsc;

// Creează un canal în main.rs
let (tx, mut rx) = mpsc::channel::<GameQuery>(100);

// Trimite query-uri către sistemul Bevy
async fn handle_player_info(
    State(query_tx): State<mpsc::Sender<GameQuery>>,
    Json(request): Json<PlayerInfoRequest>,
) -> Json<PlayerInfoResponse> {
    let (response_tx, mut response_rx) = tokio::sync::oneshot::channel();
    
    query_tx.send(GameQuery::PlayerInfo {
        player_id: request.player_id,
        response: response_tx,
    }).await.ok();
    
    // Așteaptă răspunsul
    let result = response_rx.await.unwrap_or_default();
    Json(result)
}
```

## Sfaturi

1. **Folosește serde pentru serializare:** Toate structurile trebuie să fie `Serialize`/`Deserialize`
2. **Gestionează erorile:** Folosește `Result` sau returnează status codes corespunzătoare
3. **Documentează endpoint-urile:** Adaugă comentarii explicând ce face fiecare endpoint
4. **Testează cu curl:** Poți testa endpoint-urile direct cu curl înainte de Python:

```bash
curl -X POST http://localhost:15780/api/player/info \
  -H "Content-Type: application/json" \
  -H "TOKEN: your_token" \
  -d '{"player_id": 1}'
```
