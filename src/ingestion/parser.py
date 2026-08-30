"""
Document Parser for Insurance Regulatory & Policy Markdown Files.
Extracts frontmatter metadata and structured section hierarchies.
"""

import re
from pathlib import Path
from typing import List, Dict, Optional
from pydantic import BaseModel, Field
from src.core.logging import get_logger
from src.core.exceptions import IngestionError

logger = get_logger("parser")


class ParsedSection(BaseModel):
    section_title: str
    section_id: Optional[str] = None
    content: str
    clauses: List[Dict[str, str]] = Field(default_factory=list)


class ParsedDocument(BaseModel):
    filename: str
    doc_id: str
    title: str
    category: str
    effective_date: Optional[str] = None
    authority: Optional[str] = None
    raw_text: str
    sections: List[ParsedSection] = Field(default_factory=list)


class DocumentParser:
    """Parses regulatory markdown documents with structured clause hierarchy."""

    DOC_ID_REGEX = re.compile(r"\*\*Document ID:\*\*\s*([^\n\r]+)", re.IGNORECASE)
    CATEGORY_REGEX = re.compile(r"\*\*Category:\*\*\s*([^\n\r]+)", re.IGNORECASE)
    EFFECTIVE_DATE_REGEX = re.compile(r"\*\*Effective Date:\*\*\s*([^\n\r]+)", re.IGNORECASE)
    AUTHORITY_REGEX = re.compile(r"\*\*Authority:\*\*\s*([^\n\r]+)", re.IGNORECASE)
    TITLE_REGEX = re.compile(r"^#\s+(.+)$", re.MULTILINE)
    SECTION_REGEX = re.compile(r"^(##\s+Section\s+[^:\n]+:\s*.+)$", re.MULTILINE)
    CLAUSE_REGEX = re.compile(r"^(###\s+Clause\s+[^:\n]+:\s*.+)$", re.MULTILINE)

    def parse_file(self, file_path: Path) -> ParsedDocument:
        """Parses a single regulatory document into structured format."""
        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception as e:
            raise IngestionError(f"Failed to read document {file_path}: {e}")

        # Extract frontmatter metadata
        doc_id_match = self.DOC_ID_REGEX.search(content)
        doc_id = doc_id_match.group(1).strip() if doc_id_match else file_path.stem

        cat_match = self.CATEGORY_REGEX.search(content)
        category = cat_match.group(1).strip() if cat_match else "Regulatory Policy"

        eff_match = self.EFFECTIVE_DATE_REGEX.search(content)
        effective_date = eff_match.group(1).strip() if eff_match else None

        auth_match = self.AUTHORITY_REGEX.search(content)
        authority = auth_match.group(1).strip() if auth_match else None

        title_match = self.TITLE_REGEX.search(content)
        title = title_match.group(1).strip() if title_match else file_path.stem

        # Parse sections and clauses
        sections = self._extract_sections(content)

        return ParsedDocument(
            filename=file_path.name,
            doc_id=doc_id,
            title=title,
            category=category,
            effective_date=effective_date,
            authority=authority,
            raw_text=content,
            sections=sections
        )

    def _extract_sections(self, content: str) -> List[ParsedSection]:
        sections: List[ParsedSection] = []
        section_splits = re.split(r"(?=^##\s+)", content, flags=re.MULTILINE)

        for block in section_splits:
            block = block.strip()
            if not block or block.startswith("# "):
                continue

            lines = block.splitlines()
            header_line = lines[0].replace("##", "").strip()
            section_id = header_line.split(":")[0].strip() if ":" in header_line else header_line

            # Extract clauses in this section
            clause_splits = re.split(r"(?=^###\s+)", block, flags=re.MULTILINE)
            clauses = []
            for clause_block in clause_splits:
                clause_block = clause_block.strip()
                if clause_block.startswith("###"):
                    c_lines = clause_block.splitlines()
                    c_header = c_lines[0].replace("###", "").strip()
                    c_id = c_header.split(":")[0].strip() if ":" in c_header else c_header
                    c_content = "\n".join(c_lines[1:]).strip()
                    clauses.append({
                        "clause_id": c_id,
                        "clause_title": c_header,
                        "content": c_content,
                        "full_clause_text": clause_block
                    })

            sections.append(ParsedSection(
                section_title=header_line,
                section_id=section_id,
                content=block,
                clauses=clauses
            ))

        return sections

    def parse_directory(self, dir_path: Path) -> List[ParsedDocument]:
        """Parses all markdown files in a directory."""
        if not dir_path.exists():
            raise IngestionError(f"Directory does not exist: {dir_path}")
        md_files = sorted(list(dir_path.glob("*.md")))
        parsed_docs = [self.parse_file(f) for f in md_files]
        logger.info(f"Successfully parsed {len(parsed_docs)} regulatory documents from {dir_path}")
        return parsed_docs
