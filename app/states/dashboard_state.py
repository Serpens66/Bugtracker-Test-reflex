import reflex as rx
from .bug_state import BugState, BugData


class DashboardState(rx.State):
    @rx.var
    async def stats(self) -> dict[str, int]:
        bug_state = await self.get_state(BugState)
        total = len(bug_state.bugs)
        open_bugs = len([b for b in bug_state.bugs if b["status"] == "open"])
        critical = len([b for b in bug_state.bugs if b["severity"] == "critical"])
        resolved = len([b for b in bug_state.bugs if b["status"] == "resolved"])
        return {
            "total": total,
            "open": open_bugs,
            "critical": critical,
            "resolved": resolved,
        }

    @rx.var
    async def severity_distribution(self) -> list[dict[str, str | int]]:
        bug_state = await self.get_state(BugState)
        counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}
        for b in bug_state.bugs:
            sev = b["severity"]
            if sev in counts:
                counts[sev] += 1
        colors = {
            "critical": "#ef4444",
            "high": "#f97316",
            "medium": "#eab308",
            "low": "#10b981",
        }
        return [
            {"name": k.capitalize(), "value": v, "fill": colors[k]}
            for k, v in counts.items()
            if v > 0
        ]

    @rx.var
    async def status_distribution(self) -> list[dict[str, str | int]]:
        bug_state = await self.get_state(BugState)
        counts = {"open": 0, "confirmed": 0, "in_progress": 0, "resolved": 0}
        for b in bug_state.bugs:
            st = b["status"]
            if st in counts:
                counts[st] += 1
        return [
            {"name": k.replace("_", " ").title(), "value": v} for k, v in counts.items()
        ]

    @rx.var
    async def top_tags(self) -> list[dict[str, str | int]]:
        bug_state = await self.get_state(BugState)
        tag_counts = {}
        for b in bug_state.bugs:
            for tid in b["tag_ids"]:
                tag_counts[tid] = tag_counts.get(tid, 0) + 1
        tag_id_to_name = {t["id"]: t["name"] for t in bug_state.tags}
        sorted_tags = sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        return [
            {"name": tag_id_to_name.get(tid, "Unknown"), "value": count}
            for tid, count in sorted_tags
        ]

    @rx.var
    async def recent_bugs(self) -> list[BugData]:
        bug_state = await self.get_state(BugState)
        return sorted(bug_state.bugs, key=lambda x: x["created_at"], reverse=True)[:5]