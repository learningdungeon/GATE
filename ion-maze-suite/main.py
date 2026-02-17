from nicegui import ui
from modules.grover_engine import run_scientist_grover
from modules.bb84_engine import BB84Experimental

# Mock OQD Device for local testing
class MockDevice:
    class Camera:
        def __init__(self): self.stream_url = "https://placehold.co/400x300?text=OQD+Camera+Feed"
    def __init__(self): self.camera = self.Camera()

device = MockDevice()

@ui.page('/')
def index():
    ui.label('⚛️ OQD Ion-Maze Suite').classes('text-h3 q-ma-md')
    
    with ui.tabs() as tabs:
        t1 = ui.tab('Grover Maze')
        t2 = ui.tab('BB84 Sifting')
    
    with ui.tab_panels(tabs, value=t1):
        with ui.tab_panel(t1):
            ui.label('Scientist Mode: Manual Oracle Construction').classes('text-h5')
            target = ui.input('Target State (e.g. 101)', value='101')
            sandwich = ui.checkbox('Enable X-Gate Sandwich', value=True)
            
            async def run():
                res = run_scientist_grover(target.value, sandwich.value)
                ui.notify(f"Result: {res}")
            
            ui.button('Fire Lasers', on_click=run)

        with ui.tab_panel(t2):
            bb84 = BB84Experimental(device)
            ui.label('Camera-Driven Key Exchange').classes('text-h5')
            ui.interactive_image(device.camera.stream_url).classes('w-96')
            ui.button('Exchange Ion', on_click=bb84.run_sifting_session)

ui.run(title="OQD Ion Maze", port=8080)