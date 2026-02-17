import random
from nicegui import ui

class BB84Experimental:
    def __init__(self, device):
        self.device = device
        self.shared_key = []

    async def run_sifting_session(self):
        # Alice & Bob pick random bases
        alice_basis = random.choice(['Z', 'X'])
        bob_basis = random.choice(['Z', 'X'])
        
        ui.notify(f"Alice basis: {alice_basis} | Bob basis: {bob_basis}")
        
        if alice_basis == bob_basis:
            bit = random.randint(0, 1)
            self.shared_key.append(str(bit))
            ui.notify(f"✅ Match! Key: {''.join(self.shared_key)}", type='positive')
        else:
            ui.notify("❌ Mismatch - Discarded", type='warning')