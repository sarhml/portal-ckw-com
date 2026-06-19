from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

SAMPLE_URL = "https://portal-ckw.com"
SAMPLE_KEYWORD = "彩客"


@dataclass
class NoteTag:
    """Tag associated with a keyword note."""
    name: str
    color: str = "default"


@dataclass
class KeywordNote:
    """Organized keyword note with metadata."""
    keyword: str
    content: str
    source_url: str = ""
    tags: List[NoteTag] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    importance: int = 0  # 0-5 scale

    def add_tag(self, name: str, color: str = "default") -> None:
        self.tags.append(NoteTag(name=name, color=color))

    def update_content(self, new_content: str) -> None:
        self.content = new_content
        self.updated_at = datetime.now()

    def preview(self, max_length: int = 80) -> str:
        if len(self.content) <= max_length:
            return self.content
        return self.content[:max_length] + "..."


@dataclass
class NoteCollection:
    """Collection of keyword notes with formatting utilities."""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if keyword.lower() in n.keyword.lower()]

    def find_by_tag(self, tag_name: str) -> List[KeywordNote]:
        return [
            n for n in self.notes
            if any(t.name == tag_name for t in n.tags)
        ]

    def format_summary(self) -> str:
        """Return a plain text summary of all notes."""
        if not self.notes:
            return "No notes in collection."

        lines = []
        for idx, note in enumerate(self.notes, 1):
            tags_str = ", ".join(t.name for t in note.tags) if note.tags else "none"
            lines.append(
                f"{idx}. [{note.keyword}] "
                f"Importance: {note.importance} | "
                f"Tags: {tags_str} | "
                f"Preview: {note.preview(60)}"
            )
        return "\n".join(lines)

    def format_detailed(self) -> str:
        """Return a detailed view of all notes."""
        if not self.notes:
            return "No notes in collection."

        blocks = []
        for note in self.notes:
            tags_str = ", ".join(
                f"{t.name}({t.color})" for t in note.tags
            ) if note.tags else "none"
            blocks.append(
                f"Keyword: {note.keyword}\n"
                f"Content: {note.content}\n"
                f"Source: {note.source_url}\n"
                f"Tags: {tags_str}\n"
                f"Importance: {note.importance}\n"
                f"Created: {note.created_at.isoformat()}\n"
                f"Updated: {note.updated_at.isoformat() if note.updated_at else 'never'}\n"
                + "---"
            )
        return "\n".join(blocks)

    def format_report(self, title: str = "Keyword Notes Report") -> str:
        """Generate a full report with header and footer."""
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        header = f"{title}\nGenerated: {now_str}\nTotal notes: {len(self.notes)}\n" + "=" * 40
        footer = "=" * 40 + "\nEnd of report"
        return f"{header}\n\n{self.format_detailed()}\n\n{footer}"


def demo_usage() -> None:
    """Demonstrate creation and formatting of keyword notes."""
    collection = NoteCollection()

    note1 = KeywordNote(
        keyword=SAMPLE_KEYWORD,
        content="彩客网是一个提供彩票资讯和数据分析的平台。",
        source_url=SAMPLE_URL,
        importance=4
    )
    note1.add_tag("lottery", "blue")
    note1.add_tag("data", "green")
    collection.add_note(note1)

    note2 = KeywordNote(
        keyword="彩票分析",
        content="使用历史数据预测彩票号码走势，提供图表和统计工具。",
        source_url=SAMPLE_URL + "/analysis",
        importance=3
    )
    note2.add_tag("statistics", "orange")
    collection.add_note(note2)

    note3 = KeywordNote(
        keyword="开奖结果",
        content="实时更新各类彩票开奖结果，包括双色球、大乐透等。",
        source_url=SAMPLE_URL + "/results",
        importance=5
    )
    note3.add_tag("real-time", "red")
    collection.add_note(note3)

    print("=== Summary ===")
    print(collection.format_summary())
    print("\n=== Detailed ===")
    print(collection.format_detailed())
    print("\n=== Report ===")
    print(collection.format_report("彩客笔记报告"))

    print("\nSearch for '彩客':")
    for n in collection.find_by_keyword("彩客"):
        print(f"  Found: {n.keyword} - {n.preview(50)}")

    print("Search for tag 'real-time':")
    for n in collection.find_by_tag("real-time"):
        print(f"  Found: {n.keyword} - {n.preview(50)}")


if __name__ == "__main__":
    demo_usage()