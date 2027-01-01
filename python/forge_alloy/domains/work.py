"""work — what work is wanted, who may do it, how it is checked and who accepts it.

The domain for work done by seats (agents or people) against a recipe: a
report, a question, a code change. Its formats are plain files readable
with no library and are written out in `work/SPEC.md` at the repository
root; this module is where their stage vocabulary registers with the
universal core, so a run record walks and attests like any other alloy.

Stub domain, same shape as ticketing: registered and importable today,
real Pydantic models when the first conformance fixture lands.

Reproducibility contract: work alloys are NOT in the test catalog yet.
The fixture is one small order on made-up records that each harness
takes from intake to acceptance with no change to the recipe.
"""

from __future__ import annotations

from .base import DomainExtension


class WorkDomain(DomainExtension):
    """work domain extension. Registered against id 'work'."""

    id = "work"

    def stage_types(self) -> dict[str, type]:
        """Stage types this domain owns. Currently empty stubs.

        Real schemas would be (work/SPEC.md sections 3 and 6):
            intake     → order taken, its recipe and blanks fixed
            acquire    → sources read, by content id
            inquire    → a seat's questions and their answers, each with an owner
            make       → a submission, by content id, from the seat that made it
            review     → a verdict bound to the exact submission it read
            attack     → a review whose job is to break the submission
            gate       → a named choice offered and which was taken, by whom
            accept     → the named person's acceptance of one submission
        """
        return {}

    def root_extensions(self) -> dict[str, type]:
        return {}
