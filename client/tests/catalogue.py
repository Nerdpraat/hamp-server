"""A small device catalogue shared by the client tests (the shape of the protocol `hello.devices`).

A slot carries one native Home Assistant selector with exactly one type, as the server sends it:
`entity` takes an entity id, `number` is a static slot whose value the client sends in `states`.
"""


def sensor(sid, name, kind, unit, device_class=None, number=None):
    if number is not None:
        selector = {"number": number}
    else:
        entity = {"domain": ["sensor"]}
        if device_class:
            entity["device_class"] = [device_class]
        selector = {"entity": entity}
    return {"id": sid, "name": name, "description": name, "kind": kind, "unit": unit,
            "selector": selector}


DEVICES = [
    {"id": "battery", "name": "Battery", "description": "Home battery", "category": "energy", "sensors": [
        sensor("state_of_charge", "State of Charge", "gauge", "%", device_class="battery"),
        sensor("power", "Power", "gauge", "W", device_class="power"),
        sensor("energy_charged", "Energy Charged", "counter", "kWh", device_class="energy"),
        sensor("energy_discharged", "Energy Discharged", "counter", "kWh", device_class="energy"),
        sensor("capacity", "Capacity", "gauge", "Wh",
               number={"min": 0, "max": 100000, "step": 0.1, "unit_of_measurement": "Wh", "mode": "box"})]},
    {"id": "electricitymeter", "name": "Electricity Meter", "description": "Grid", "category": "utilities",
     "sensors": [
         sensor("energy_import", "Energy Import", "counter", "kWh", device_class="energy"),
         sensor("energy_export", "Energy Export", "counter", "kWh", device_class="energy"),
         sensor("power_import", "Power Import", "gauge", "W", device_class="power"),
         sensor("power_export", "Power Export", "gauge", "W", device_class="power"),
         sensor("price_import", "Import Price", "gauge", "/kWh")]},
    {"id": "heatpump", "name": "Heatpump", "description": "Heating", "category": "climate", "sensors": [
        sensor("power", "Power", "gauge", "W", device_class="power"),
        sensor("supply_temp", "Supply Temperature", "gauge", "°C", device_class="temperature"),
        sensor("cop", "COP", "gauge", "")]},
    {"id": "watermeter", "name": "Water Meter", "description": "Water", "category": "utilities", "sensors": [
        sensor("consumption", "Water Consumption", "counter", "m3", device_class="water")]},
]
