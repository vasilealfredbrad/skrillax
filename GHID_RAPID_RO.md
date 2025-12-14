# Ghid Rapid - Extindere cu Python

## Ce Ai Nevoie

1. **Server Rust** - Deja ai asta! Serverul rulează și expune un API HTTP
2. **Python 3.8+** - Pentru modulele tale
3. **Biblioteca `requests`** - Pentru HTTP requests

## Pași Rapizi

### 1. Instalează Dependențele Python

```bash
cd examples/python_modules
pip install -r requirements.txt
```

### 2. Testează Conexiunea cu Serverul

Serverul Rust rulează deja pe portul configurat (vezi `configs/agent_server.toml`).

Testează conexiunea:

```python
from silkroad_client import SilkroadClient

client = SilkroadClient(
    base_url="http://localhost:15780",  # Portul din config
    auth_token="token_tau_aici"  # Token-ul generat de server
)

status = client.get_server_status()
print(status)
```

### 3. Creează Primul Tău Modul

Creează un fișier `my_module.py`:

```python
from silkroad_client import SilkroadClient

class MyModule:
    def __init__(self, api_client):
        self.api = api_client
    
    def do_something(self):
        # Folosește API-ul Rust aici
        status = self.api.get_server_status()
        return f"Server is {status['population']}"
```

### 4. Adaugă Endpoint-uri Noi în Rust (Opțional)

Dacă ai nevoie de funcționalități noi în API:

1. Deschide `silkroad-agent/src/login/web.rs`
2. Adaugă un handler nou:

```rust
async fn handle_my_endpoint() -> Json<serde_json::Value> {
    Json(serde_json::json!({"message": "Hello from Rust!"}))
}
```

3. Adaugă ruta în router:

```rust
let router = Router::new()
    .route("/status", get(handle_capacity))
    .route("/request", post(handle_spot_request))
    .route("/api/my-endpoint", get(handle_my_endpoint))  // NOU
    .with_state(state);
```

4. Recompilează: `cargo build --release`

### 5. Folosește Endpoint-ul Nou în Python

```python
# În client.py, adaugă:
def my_endpoint(self):
    return self._request('GET', '/api/my-endpoint')

# Apoi folosește-l:
result = client.my_endpoint()
print(result)
```

## Exemple de Module

### Modul Simplu - Logger

```python
from silkroad_client import SilkroadClient
import logging

class ServerLogger:
    def __init__(self, api_client):
        self.api = api_client
        logging.basicConfig(level=logging.INFO)
    
    def log_server_status(self):
        status = self.api.get_server_status()
        logging.info(f"Server population: {status['population']}")
        logging.info(f"Server healthy: {status['healthy']}")
```

### Modul - Event Handler

```python
from silkroad_client import SilkroadClient
import time

class EventHandler:
    def __init__(self, api_client):
        self.api = api_client
        self.running = False
    
    def start_monitoring(self):
        self.running = True
        while self.running:
            status = self.api.get_server_status()
            if status['population'] == 'Full':
                print("Server is full!")
            time.sleep(60)  # Verifică la fiecare minut
```

## Structura Recomandată

```
proiectul_tau/
├── rust_server/          # Serverul Rust existent
├── python_modules/       # Modulele tale Python
│   ├── silkroad_client/  # Client library (copiază din examples)
│   ├── my_module.py      # Modulul tău
│   └── main.py           # Entry point
└── README.md
```

## Avantaje ale Acestei Arhitecturi

✅ **Rust pentru performanță:**
- Game engine rapid
- Networking eficient
- Gestionare memorie sigură

✅ **Python pentru flexibilitate:**
- Dezvoltare rapidă
- Multe biblioteci disponibile
- Ușor de modificat și extins

✅ **Separare clară:**
- Logica de joc în Rust
- Logica de business în Python
- Ușor de testat și debugat

## Sfaturi

1. **Start mic:** Începe cu module simple care doar citesc date
2. **Testează des:** Testează fiecare modul independent
3. **Documentează:** Scrie comentarii și docstrings
4. **Folosește type hints:** Ajută la debugging în Python

## Probleme Comune

### "Connection refused"
- Verifică că serverul Rust rulează
- Verifică portul în config
- Verifică firewall-ul

### "Invalid auth token"
- Obține token-ul corect din log-urile serverului Rust
- Token-ul e generat la pornirea serverului

### "Module not found"
- Instalează dependențele: `pip install -r requirements.txt`
- Verifică că ești în directorul corect

## Resurse

- Vezi `EXTENDING.md` pentru detalii complete
- Vezi `examples/` pentru exemple de cod
- Documentația Axum: https://docs.rs/axum/
- Documentația Requests (Python): https://requests.readthedocs.io/

## Următorii Pași

1. ✅ Citește acest ghid
2. ✅ Rulează exemplele din `examples/`
3. ✅ Creează primul tău modul
4. ✅ Extinde API-ul Rust dacă e necesar
5. ✅ Construiește funcționalități mai complexe

Baftă! 🚀
