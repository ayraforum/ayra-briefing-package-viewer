import unittest
from pathlib import Path

from ayra_package_viewer.builder import Document, Package, Section, build_html, inline


def document(identifier: str, title: str, body: str, order: int) -> Document:
    return Document(
        id=identifier,
        title=title,
        rel_path=f"{identifier}.md",
        body_md=body,
        summary="",
        labels=[],
        order=order,
    )


class ResolutionLinkTests(unittest.TestCase):
    def test_confirmation_needed_placeholder_uses_red_warning_class(self) -> None:
        rendered = inline("{{CONFIRMATION NEEDED: hours per week or month}}")

        self.assertIn('class="merge confirmation-needed"', rendered)

    def test_work_in_progress_placeholder_uses_red_warning_class(self) -> None:
        rendered = inline("{{WORK IN PROGRESS: DO NOT CIRCULATE}}")

        self.assertIn('class="merge confirmation-needed"', rendered)

    def test_plain_resolution_ids_link_to_the_resolution_panel(self) -> None:
        index = document(
            "doc-index",
            "Resolution Index",
            "See 2026-07-001 before 2026-07-002.",
            1,
        )
        first = document(
            "doc-first",
            "2026-07-001 — First resolution",
            "This resolution depends on 2026-07-002.",
            2,
        )
        second = document(
            "doc-second",
            "2026-07-002 — Second resolution",
            "This follows 2026-07-001.",
            3,
        )
        section = Section("voting", "Voting", "", [index, first, second])
        package = Package(
            root=Path("."),
            title="Test",
            subtitle="",
            labels=[],
            audience="",
            output=Path("test.html"),
            instructions_output=Path("build-instructions.html"),
            landing_md="Review 2026-07-001.",
            landing_intro="",
            sections=[section],
        )

        html = build_html(package)

        self.assertIn(
            '<a class="resolution-link" href="#voting/doc-first">2026-07-001</a>',
            html,
        )
        self.assertIn(
            '<a class="resolution-link" href="#voting/doc-second">2026-07-002</a>',
            html,
        )
        self.assertNotIn(
            '<a class="resolution-link" href="#voting/doc-index">2026-07-001</a>',
            html,
        )

    def test_existing_markdown_links_are_not_nested(self) -> None:
        target = document(
            "doc-target",
            "2026-07-001 — Resolution",
            "",
            1,
        )
        reference = document(
            "doc-reference",
            "Reference",
            "[2026-07-001](https://example.com/resolution)",
            2,
        )
        section = Section("voting", "Voting", "", [target, reference])
        package = Package(
            root=Path("."),
            title="Test",
            subtitle="",
            labels=[],
            audience="",
            output=Path("test.html"),
            instructions_output=Path("build-instructions.html"),
            landing_md="",
            landing_intro="",
            sections=[section],
        )

        html = build_html(package)

        self.assertIn(
            '<a href="https://example.com/resolution">2026-07-001</a>',
            html,
        )
        self.assertNotIn('<a href="https://example.com/resolution"><a', html)

    def test_supporting_material_wikilinks_use_source_path_aliases(self) -> None:
        supporting = document(
            "doc-supporting",
            "Governance and Council status",
            "",
            1,
        )
        supporting.rel_path = "Governance and Council status"
        supporting.link_paths = [
            "Governance and Council status",
            "key-material/02-governance-cycle-and-council-status.md",
        ]
        agenda = document(
            "doc-agenda",
            "Board Meeting Agenda",
            "Supporting material: [[../key-material/02-governance-cycle-and-council-status]].",
            2,
        )
        section = Section("documents", "Documents", "", [supporting, agenda])
        package = Package(
            root=Path("."),
            title="Test",
            subtitle="",
            labels=[],
            audience="",
            output=Path("test.html"),
            instructions_output=Path("build-instructions.html"),
            landing_md="",
            landing_intro="",
            sections=[section],
        )

        html = build_html(package)

        self.assertIn(
            '<a href="#documents/doc-supporting">Governance and Council status</a>',
            html,
        )

    def test_plain_document_titles_link_to_supporting_material(self) -> None:
        supporting = document(
            "doc-supporting",
            "Governance and Council status",
            "",
            1,
        )
        agenda = document(
            "doc-agenda",
            "Board Meeting Agenda",
            "Review Governance and Council status before the meeting.",
            2,
        )
        section = Section("documents", "Documents", "", [supporting, agenda])
        package = Package(
            root=Path("."),
            title="Test",
            subtitle="",
            labels=[],
            audience="",
            output=Path("test.html"),
            instructions_output=Path("build-instructions.html"),
            landing_md="",
            landing_intro="",
            sections=[section],
        )

        html = build_html(package)

        self.assertIn(
            '<a class="supporting-material-link" href="#documents/doc-supporting">'
            "Governance and Council status</a>",
            html,
        )


if __name__ == "__main__":
    unittest.main()
