from interface.view.dashboard import DashBoard

class PumpStatus (DashBoard):
	def __init__(self, title, columns: list)->None:
		super().__init__(title, columns)
	def set_rows(self)->None:
		self.add_row()
