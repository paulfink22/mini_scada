from interface.model.setup import Setup
from interface.model.connection import ModbusConnection
from interface.view.messages import Message
from pymodbus.client import ModbusSerialClient
from interface.view.dashboard import DashBoard

main_messages: Message=Message()

config_system: Setup=Setup()
config_system.setup_connection()
