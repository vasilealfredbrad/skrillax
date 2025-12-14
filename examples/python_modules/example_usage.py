"""
Exemplu de utilizare a modulelor Python cu serverul Rust.
"""

from silkroad_client import SilkroadClient
from shop_module import ShopModule


def main():
    # Inițializează clientul pentru API-ul Rust
    # Înlocuiește cu URL-ul și token-ul tău real
    client = SilkroadClient(
        base_url="http://localhost:15780",
        auth_token="your_auth_token_here"
    )
    
    # Verifică statusul serverului
    try:
        status = client.get_server_status()
        print(f"Server status: {status}")
        print(f"Population: {status.get('population', 'Unknown')}")
    except Exception as e:
        print(f"Error checking server status: {e}")
        return
    
    # Creează un modul de shop
    shop = ShopModule(api_client=client)
    
    # Listează item-urile disponibile
    print("\nAvailable items:")
    items = shop.list_items()
    for item in items:
        print(f"  - {item['name']}: {item['price']} gold")
    
    # Aplică un discount
    print("\nApplying 20% discount to first item...")
    shop.apply_discount(item_id=1, discount_percent=20)
    
    # Listează din nou pentru a vedea discount-ul
    print("\nItems after discount:")
    items = shop.list_items()
    for item in items:
        price = item.get('price', item.get('original_price', 0))
        original = item.get('original_price')
        if original:
            print(f"  - {item['name']}: {price} gold (was {original})")
        else:
            print(f"  - {item['name']}: {price} gold")
    
    # Exemplu de cumpărare
    print("\nAttempting purchase...")
    result = shop.purchase_item(player_id=1, item_id=1, quantity=2)
    print(f"Purchase result: {result}")


if __name__ == "__main__":
    main()
