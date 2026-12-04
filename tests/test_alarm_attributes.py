"""Fixture tests for the named-alarm attributes on the global flag entities.

``AirPackBinarySensor.extra_state_attributes`` is the only place where a raised
global flag (0x2000 / 0x2001) is translated into alarm names. The dangerous
failure mode is a shared register being reported under one code: a raised
0x20C6 must never be labelled "E196" when E198/E199 may be the real cause.

binary_sensor.py imports Home Assistant, so the class is loaded straight from
source with the HA names stubbed out; no Home Assistant install is required.
"""
import ast
import importlib.util
import unittest
from pathlib import Path

BASE = Path(__file__).parents[1] / "custom_components" / "airpack_home"
BINARY_SENSOR_PATH = BASE / "binary_sensor.py"
CONST_PATH = BASE / "const.py"

_spec = importlib.util.spec_from_file_location("airpack_const_attrs", CONST_PATH)
assert _spec is not None and _spec.loader is not None
const = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(const)


def _load_sensor_class():
    """Exec only the AirPackBinarySensor class with stubbed HA base classes."""
    source = BINARY_SENSOR_PATH.read_text(encoding="utf-8")
    tree = ast.parse(source)
    node = next(
        n for n in tree.body
        if isinstance(n, ast.ClassDef) and n.name == "AirPackBinarySensor"
    )

    class _Entity:
        def __init__(self, coordinator=None, *args, **kwargs):
            self.coordinator = coordinator

    class CoordinatorEntity(_Entity):
        pass

    class BinarySensorEntity(_Entity):
        pass

    namespace = {
        "CoordinatorEntity": CoordinatorEntity,
        "BinarySensorEntity": BinarySensorEntity,
        "AirPackCoordinator": object,
        "ConfigEntry": object,
        "HomeAssistant": object,
        "AddEntitiesCallback": object,
        "BinarySensorDeviceClass": type("BinarySensorDeviceClass", (), {"PROBLEM": "problem"}),
        "ALARM_REGISTERS": const.ALARM_REGISTERS,
        "ADDRESS_ALIASES": const.ADDRESS_ALIASES,
        "DOMAIN": const.DOMAIN,
        "GROUP_SENSORS_PREFIX": const.GROUP_SENSORS_PREFIX,
    }
    module = ast.Module(body=[node], type_ignores=[])
    exec(compile(module, str(BINARY_SENSOR_PATH), "exec"), namespace)  # noqa: S102 - controlled source
    return namespace["AirPackBinarySensor"]


AirPackBinarySensor = _load_sensor_class()


class _Coordinator:
    def __init__(self, data):
        self.data = data


class _Entry:
    entry_id = "test_entry"


def make_sensor(key, data):
    return AirPackBinarySensor(_Coordinator(data), _Entry(), key, "name", None)


class TestAlarmAttributes(unittest.TestCase):
    def test_shared_register_is_never_named_as_one_code(self):
        """E198 alone must not be reported as "E196: ..."."""
        sensor = make_sensor("any_warning", {"any_warning": True, "E198": True})
        attrs = sensor.extra_state_attributes
        joined = " | ".join(attrs["active_alarms"])
        self.assertNotIn("E196: ", joined)
        self.assertIn("0x20C6", joined)
        for code in ("E196", "E197", "E198", "E199"):
            self.assertIn(code, joined, f"{code} missing from the candidate list")
        self.assertEqual(attrs["ambiguous_registers"], ["0x20C6"])

    def test_plain_alarm_is_named(self):
        sensor = make_sensor("any_warning", {"any_warning": True, "E250": True})
        attrs = sensor.extra_state_attributes
        self.assertEqual(len(attrs["active_alarms"]), 1)
        self.assertTrue(attrs["active_alarms"][0].startswith("E250: "))
        self.assertEqual(attrs["ambiguous_registers"], [])

    def test_raw_value_of_shared_register_is_exposed_even_when_flag_is_off(self):
        sensor = make_sensor("any_warning", {"any_warning": False, "raw_20C6": 0})
        attrs = sensor.extra_state_attributes
        self.assertEqual(attrs["active_alarms"], [])
        self.assertEqual(attrs["raw_20C6"], 0)

    def test_bitfield_value_passes_through(self):
        """A raw value above 1 proves the register is a bitfield: keep it visible."""
        sensor = make_sensor("any_warning", {"any_warning": True, "E198": True, "raw_20C6": 5})
        attrs = sensor.extra_state_attributes
        self.assertEqual(attrs["raw_20C6"], 5)
        self.assertEqual(attrs["ambiguous_registers"], ["0x20C6"])

    def test_s_type_uses_s_codes_only(self):
        sensor = make_sensor("any_error", {"any_error": True, "S2": True, "E250": True})
        joined = " | ".join(sensor.extra_state_attributes["active_alarms"])
        self.assertIn("S2", joined)
        self.assertNotIn("E250", joined)
        self.assertEqual(sensor.extra_state_attributes["ambiguous_registers"], [])

    def test_all_off_yields_empty_list(self):
        attrs = make_sensor("any_warning", {"any_warning": False}).extra_state_attributes
        self.assertEqual(attrs["active_alarms"], [])
        self.assertEqual(attrs["ambiguous_registers"], [])

    def test_missing_data_yields_empty_attributes(self):
        attrs = make_sensor("any_warning", None).extra_state_attributes
        self.assertEqual(attrs["active_alarms"], [])
        self.assertEqual(attrs["ambiguous_registers"], [])

    def test_non_flag_entity_has_no_attributes(self):
        self.assertEqual(make_sensor("E250", {"any_warning": True, "E250": True}).extra_state_attributes, {})


if __name__ == "__main__":
    unittest.main()
