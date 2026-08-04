from typing import Any, Protocol
import sys
from ilikepy.parser import Term, Like, Not, Group, Conjunction, Disjunction

class Visitor(Protocol):
	def visit(self, term: Term) -> Any:
		...

	def visit_like(self, like: Like) -> Any:
		...

	def visit_not(self, not_: Not) -> Any:
		...

	def visit_group(self, group: Group) -> Any:
		...

	def visit_conjunct(self, conj: Conjunction) -> Any:
		...

	def visit_disjunct(self, disj: Disjunction) -> Any:
		...

class Printer:
	def visit(self, term: Term) -> None:
		term.visit(self)
		sys.stdout.write('\n')

	def visit_like(self, like: Like) -> None:
		sys.stdout.write(' LIKE "')
		sys.stdout.write(like.like)
		sys.stdout.write('" ')

	def visit_not(self, not_: Not) -> None:
		sys.stdout.write(" NOT ")
		not_.children[0].visit(self)

	def visit_group(self, group: Group) -> None:
		sys.stdout.write(" (")
		for i in group.children:
			i.visit(self)
		sys.stdout.write(") ")

	def visit_conjunct(self, conj: Conjunction) -> None:
		for i, chd in enumerate(conj.children):
			chd.visit(self)
			if i + 1 < len(conj.children):
				sys.stdout.write(" AND ")

	def visit_disjunct(self, disj: Disjunction) -> None:
		for i, chd in enumerate(disj.children):
			chd.visit(self)
			if i + 1 < len(disj.children):
				sys.stdout.write(" OR ")