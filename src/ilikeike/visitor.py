from typing import Any, Protocol
import sys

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

class Printer:
	def visit(self, term) -> Any:
		term.visit(self)
		sys.stdout.write('\n')

	def visit_like(self, like) -> None:
		sys.stdout.write(' "')
		sys.stdout.write(like.like)
		sys.stdout.write('" ')

	def visit_not(self, not_) -> Any:
		sys.stdout.write(" NOT ")
		not_.children[0].visit(self)

	def visit_group(self, group) -> Any:
		sys.stdout.write(" (")
		for i in group.children:
			i.visit(self)
		sys.stdout.write(") ")

	def visit_conjunct(self, conj) -> Any:
		for i, chd in enumerate(conj.children):
			chd.visit(self)
			if i + 1 < len(conj.children):
				sys.stdout.write(" AND ")

	def visit_disjunct(self, disj) -> Any:
		for i, chd in enumerate(disj.children):
			chd.visit(self)
			if i + 1 < len(disj.children):
				sys.stdout.write(" OR ")
