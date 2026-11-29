from rich.console import Console
from rich.table import Table, Column

class DashBoard (Table):
	def __init__(self, title: str, col_names: list)-> None:
		cols: list=list()
		item: str=str()
		for item in col_names:
			cols.append(Column(header=item, justify="right"))
		super().__init__(*cols, title=title)
	def render_table(self, console: Console)->None:
		console.print(self)
