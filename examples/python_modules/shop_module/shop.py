"""
Modul de shop - exemplu de modul Python care extinde funcționalitatea.
"""

from typing import Dict, List, Optional
from silkroad_client import SilkroadClient


class ShopModule:
    """
    Modul pentru gestionarea unui shop în joc.
    
    Acest modul demonstrează cum poți crea logica de business în Python
    și să o integrezi cu serverul Rust prin API.
    """
    
    def __init__(self, api_client: SilkroadClient, db_connection=None):
        """
        Inițializează modulul shop.
        
        Args:
            api_client: Client pentru API-ul Rust
            db_connection: Conexiune la baza de date (opțional, pentru date locale)
        """
        self.api_client = api_client
        self.db = db_connection
        self.items = {}  # Cache local pentru items
    
    def list_items(self, category: Optional[str] = None) -> List[Dict]:
        """
        Listează item-urile disponibile în shop.
        
        Args:
            category: Categoria de item-uri (opțional)
            
        Returns:
            Lista de item-uri
        """
        # Aici ai putea face un request către API-ul Rust
        # De exemplu: return self.api_client.get_shop_items(category)
        
        # Pentru exemplu, returnăm date mock:
        items = [
            {
                'id': 1,
                'name': 'Sword of Power',
                'price': 1000,
                'category': 'weapon'
            },
            {
                'id': 2,
                'name': 'Health Potion',
                'price': 50,
                'category': 'consumable'
            }
        ]
        
        if category:
            items = [item for item in items if item['category'] == category]
        
        return items
    
    def purchase_item(self, player_id: int, item_id: int, quantity: int = 1) -> Dict:
        """
        Cumpără un item pentru un jucător.
        
        Args:
            player_id: ID-ul jucătorului
            item_id: ID-ul item-ului
            quantity: Cantitatea
            
        Returns:
            Rezultatul tranzacției
        """
        # Logica de business în Python
        item = self._get_item(item_id)
        if not item:
            return {'success': False, 'error': 'Item not found'}
        
        total_price = item['price'] * quantity
        
        # Aici ai putea verifica dacă jucătorul are suficiente gold
        # folosind API-ul: player_gold = self.api_client.get_player_gold(player_id)
        
        # Aici ai putea efectua tranzacția prin API
        # result = self.api_client.purchase_item(player_id, item_id, quantity)
        
        # Pentru exemplu:
        return {
            'success': True,
            'item_id': item_id,
            'quantity': quantity,
            'total_price': total_price,
            'message': f'Purchased {quantity}x {item["name"]}'
        }
    
    def _get_item(self, item_id: int) -> Optional[Dict]:
        """Obține un item după ID."""
        items = self.list_items()
        return next((item for item in items if item['id'] == item_id), None)
    
    def apply_discount(self, item_id: int, discount_percent: float):
        """
        Aplică un discount la un item.
        
        Args:
            item_id: ID-ul item-ului
            discount_percent: Procentul de discount (0-100)
        """
        item = self._get_item(item_id)
        if item:
            original_price = item['price']
            item['price'] = int(original_price * (1 - discount_percent / 100))
            item['original_price'] = original_price
            item['discount'] = discount_percent
