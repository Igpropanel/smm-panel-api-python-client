import os

from smm_client import SmmPanel

panel = SmmPanel(
    api_url=os.environ["SMM_API_URL"],  # e.g. https://igpropanel.com/api/v2
    api_key=os.environ["SMM_API_KEY"],
)

services = panel.services()
print(len(services), "services; first:", services[0])

# Place one order, store the id first, then poll (replace with real values):
# order = panel.add(service=1, link="https://example.com/post", quantity=100)
# print(panel.wait_until_final(order["order"]))
