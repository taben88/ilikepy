from typing import Any, Protocol


class Visitor(Protocol):
	def visit(self, term) -> Any:
		...

	def visit_like(self, like) -> Any:
		...

	def visit_not(self, not_) -> Any:
		...

	def visit_group(self, group) -> Any:
		...

	def visit_conjunct(self, conj) -> Any:
		...

	def visit_disjunct(self, disj) -> Any:
		...