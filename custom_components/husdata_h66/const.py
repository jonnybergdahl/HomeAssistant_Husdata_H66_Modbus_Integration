"""Constants for the Husdata H66 integration."""

from __future__ import annotations

import logging
from typing import Final

DOMAIN: Final = "husdata_h66"
LOGGER = logging.getLogger(__package__)

MANUFACTURER: Final = "Husdata"
MODEL: Final = "H66"

CONF_UNIT_ID: Final = "unit_id"
# A Modbus TCP proxy to connect through instead of the H66 itself. The H66
# accepts only one Modbus client, so a proxy lets several share it.
CONF_MODBUS_HOST: Final = "modbus_host"
CONF_REGISTERS: Final = "registers"
CONF_FIRMWARE: Final = "firmware"
CONF_CONTROLLER: Final = "controller"

DEFAULT_PORT: Final = 502
DEFAULT_UNIT_ID: Final = 1

CONF_SCAN_INTERVAL: Final = "scan_interval"
DEFAULT_SCAN_INTERVAL: Final = 30
MIN_SCAN_INTERVAL: Final = 10
MAX_SCAN_INTERVAL: Final = 300
