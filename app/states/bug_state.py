import reflex as rx
from typing import TypedDict, Optional, Union
from datetime import datetime, timezone
import uuid


class TagData(TypedDict):
    id: str
    name: str
    color: str


class TagSuggestionData(TypedDict):
    id: str
    name: str
    suggested_category: str
    suggested_by: str
    status: str


class BugData(TypedDict):
    id: str
    game_id: str
    title: str
    description: str
    how_to_reproduce: str
    steps_to_reproduce: str
    what_happened: str
    what_should_happen: str
    severity: str
    status: str
    reporter_name: str
    reporter_id: str
    created_at: str
    updated_at: str
    tag_ids: list[str]
    is_archived: bool


class SolutionData(TypedDict):
    id: str
    bug_id: str
    author_name: str
    content: str
    parsed_content: str
    is_workaround: bool
    upvotes: int
    downvotes: int
    created_at: str


class WorkaroundRatingData(TypedDict):
    id: str
    solution_id: str
    bug_id: str
    rater_name: str
    rating: int


class RatingData(TypedDict):
    id: str
    bug_id: str
    rater_name: str
    frequency_rating: int
    criticality_rating: int


class BugState(rx.State):
    bugs: list[BugData] = [
        {
            "id": "1",
            "game_id": "game-1",
            "title": "Application crashes on login with special characters",
            "description": "A critical issue where special characters in the login field cause a hard crash of the application backend.",
            "how_to_reproduce": """1. Go to login page
2. Enter username
3. Enter emoji in password field
4. Click login""",
            "steps_to_reproduce": """1. Go to login page
2. Enter username
3. Enter emoji in password field
4. Click login""",
            "what_happened": "When a user enters a password with characters like emoji, the app crashes completely.",
            "what_should_happen": "The app should show an error or accept the characters.",
            "severity": "critical",
            "status": "open",
            "reporter_name": "John Doe",
            "reporter_id": "user-reg-1",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "tag_ids": ["platform-pc", "type-technical"],
            "is_archived": False,
        },
        {
            "id": "2",
            "game_id": "game-2",
            "title": "Sidebar toggle icon alignment",
            "description": "Visual inconsistency in the mobile layout regarding the sidebar navigation icon centering.",
            "how_to_reproduce": """1. Open mobile view
2. Inspect the top left corner""",
            "steps_to_reproduce": """1. Open mobile view
2. Inspect the top left corner""",
            "what_happened": "The hamburger menu icon is shifted 2px to the left.",
            "what_should_happen": "The icon should be perfectly centered.",
            "severity": "low",
            "status": "in_progress",
            "reporter_name": "Jane Smith",
            "reporter_id": "user-reg-1",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "tag_ids": ["platform-console", "type-ui"],
            "is_archived": False,
        },
    ]
    current_game_id: str = ""
    tags: list[TagData] = [
        {"id": "platform-pc", "name": "PC", "color": "blue"},
        {"id": "platform-console", "name": "Console", "color": "blue"},
        {"id": "platform-handheld", "name": "Handheld", "color": "blue"},
        {"id": "mode-sp", "name": "Singleplayer", "color": "green"},
        {"id": "mode-mp", "name": "Multiplayer", "color": "green"},
        {"id": "type-technical", "name": "Technical", "color": "red"},
        {"id": "type-ui", "name": "UI", "color": "purple"},
        {"id": "type-gameplay", "name": "Gameplay", "color": "amber"},
    ]
    suggested_tags: list[TagSuggestionData] = []
    solutions: dict[str, list[SolutionData]] = {}
    workaround_ratings: dict[str, list[WorkaroundRatingData]] = {}
    ratings: dict[str, list[RatingData]] = {}
    severity_filter: str = "all"
    status_filter: str = "all"
    platform_filter: str = "all"
    mode_filter: str = "all"
    bugtype_filter: str = "all"
    tag_filter: str = "all"
    search_query: str = ""
    sort_by: str = "newest"
    show_report_form: bool = False
    new_tag_name: str = ""
    selected_tag_ids: list[str] = []
    tag_colors: list[str] = [
        "blue",
        "purple",
        "red",
        "green",
        "amber",
        "pink",
        "cyan",
        "indigo",
    ]
    show_advanced_search: bool = False
    search_match_mode: str = "any"
    search_scope: str = "full_bugreport"

    @rx.event
    def load_game_bugs(self):
        self.current_game_id = self.router.page.params.get("game_id", "")

    @rx.event
    def toggle_advanced_search(self):
        self.show_advanced_search = not self.show_advanced_search

    @rx.event
    def set_search_match_mode(self, mode: str):
        self.search_match_mode = mode

    @rx.event
    def set_search_scope(self, scope: str):
        self.search_scope = scope

    @rx.var
    def platform_tags(self) -> list[TagData]:
        return [t for t in self.tags if t["id"].startswith("platform-")]

    @rx.var
    def mode_tags(self) -> list[TagData]:
        return [t for t in self.tags if t["id"].startswith("mode-")]

    @rx.var
    def bugtype_tags(self) -> list[TagData]:
        return [t for t in self.tags if t["id"].startswith("type-")]

    @rx.var
    def custom_tags(self) -> list[TagData]:
        return [
            t
            for t in self.tags
            if not (
                t["id"].startswith("platform-")
                or t["id"].startswith("mode-")
                or t["id"].startswith("type-")
            )
        ]

    @rx.var
    def archived_bugs(self) -> list[BugData]:
        if self.current_game_id:
            return [
                b
                for b in self.bugs
                if b["is_archived"] and b.get("game_id") == self.current_game_id
            ]
        return [b for b in self.bugs if b["is_archived"]]

    @rx.var
    def bug_rating_stats(
        self,
    ) -> dict[str, dict[str, float | int | list[int] | str | bool]]:
        stats = {}
        for bug in self.bugs:
            r_list = self.ratings.get(bug["id"], [])
            count = len(r_list)
            if count == 0:
                stats[bug["id"]] = {
                    "avg_freq": 0.0,
                    "avg_crit": 0.0,
                    "freq_dist": [0, 0, 0, 0, 0],
                    "crit_dist": [0, 0, 0, 0, 0],
                    "count": 0,
                    "has_ratings": False,
                }
            else:
                avg_f = sum((r["frequency_rating"] for r in r_list)) / count
                avg_c = sum((r["criticality_rating"] for r in r_list)) / count
                f_dist = [0, 0, 0, 0, 0]
                c_dist = [0, 0, 0, 0, 0]
                for r in r_list:
                    if 0 <= r["frequency_rating"] <= 4:
                        f_dist[r["frequency_rating"]] += 1
                    if 0 <= r["criticality_rating"] <= 4:
                        c_dist[r["criticality_rating"]] += 1
                stats[bug["id"]] = {
                    "avg_freq": round(avg_f, 1),
                    "avg_crit": round(avg_c, 1),
                    "freq_dist": f_dist,
                    "crit_dist": c_dist,
                    "count": count,
                    "has_ratings": True,
                }
        return stats

    @rx.var
    def filtered_bugs(self) -> list[BugData]:
        filtered = [
            b
            for b in self.bugs
            if not b["is_archived"] and b.get("game_id") == self.current_game_id
        ]
        if self.search_query.strip() != "":
            words = self.search_query.lower().split()

            @rx.event
            def bug_matches(bug):
                if self.search_scope == "title_only":
                    searchable = bug["title"].lower()
                else:
                    searchable = " ".join(
                        [
                            bug["title"].lower(),
                            bug["how_to_reproduce"].lower(),
                            bug["what_happened"].lower(),
                            bug["what_should_happen"].lower(),
                            bug["description"].lower(),
                        ]
                    )
                if self.search_scope in ("include_workarounds", "include_discussions"):
                    bug_solutions = self.solutions.get(bug["id"], [])
                    for sol in bug_solutions:
                        searchable += " " + sol["content"].lower()
                if self.search_match_mode == "all":
                    return all((w in searchable for w in words))
                else:
                    return any((w in searchable for w in words))

            filtered = [b for b in filtered if bug_matches(b)]
        if self.severity_filter != "all":
            filtered = [b for b in filtered if b["severity"] == self.severity_filter]
        if self.status_filter != "all":
            filtered = [b for b in filtered if b["status"] == self.status_filter]
        if self.platform_filter != "all":
            filtered = [b for b in filtered if self.platform_filter in b["tag_ids"]]
        if self.mode_filter != "all":
            filtered = [b for b in filtered if self.mode_filter in b["tag_ids"]]
        if self.bugtype_filter != "all":
            filtered = [b for b in filtered if self.bugtype_filter in b["tag_ids"]]
        if self.tag_filter != "all":
            filtered = [b for b in filtered if self.tag_filter in b["tag_ids"]]
        if self.sort_by == "newest":
            filtered = sorted(filtered, key=lambda x: x["created_at"], reverse=True)
        elif self.sort_by == "oldest":
            filtered = sorted(filtered, key=lambda x: x["created_at"])
        elif self.sort_by == "most_critical":
            priority = {"critical": 0, "high": 1, "medium": 2, "low": 3}
            filtered = sorted(filtered, key=lambda x: priority.get(x["severity"], 4))
        return filtered

    @rx.event
    def toggle_report_form(self):
        self.show_report_form = not self.show_report_form

    @rx.event
    def toggle_tag_selection(self, tag_id: str):
        if tag_id in self.selected_tag_ids:
            self.selected_tag_ids.remove(tag_id)
        else:
            self.selected_tag_ids.append(tag_id)

    @rx.event
    def add_new_tag(self):
        if not self.new_tag_name:
            return
        custom_count = len(
            [
                t
                for t in self.selected_tag_ids
                if not (
                    t.startswith("platform-")
                    or t.startswith("mode-")
                    or t.startswith("type-")
                )
            ]
        )
        if custom_count >= 6:
            return rx.toast.error("Maximum 6 custom tags allowed.")
        color = self.tag_colors[len(self.tags) % len(self.tag_colors)]
        new_id = str(uuid.uuid4())
        self.tags.append({"id": new_id, "name": self.new_tag_name, "color": color})
        self.selected_tag_ids.append(new_id)
        self.new_tag_name = ""

    @rx.event
    async def suggest_tag(self, form_data: dict):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return rx.toast.error("Must be logged in to suggest tags.")
        name = form_data.get("name", "").strip()
        category = form_data.get("category", "custom")
        if not name:
            return rx.toast.error("Tag name is required.")
        self.suggested_tags.append(
            {
                "id": str(uuid.uuid4()),
                "name": name,
                "suggested_category": category,
                "suggested_by": auth.current_user["username"],
                "status": "pending",
            }
        )
        return rx.toast.success("Tag suggestion submitted for review!")

    @rx.event
    def approve_tag_suggestion(self, suggestion_id: str):
        for s in self.suggested_tags:
            if s["id"] == suggestion_id and s["status"] == "pending":
                s["status"] = "approved"
                color = self.tag_colors[len(self.tags) % len(self.tag_colors)]
                new_id = (
                    s["suggested_category"] + "-" + str(uuid.uuid4())
                    if s["suggested_category"] != "custom"
                    else str(uuid.uuid4())
                )
                self.tags.append({"id": new_id, "name": s["name"], "color": color})
                return rx.toast.success("Tag approved and added.")

    @rx.event
    def reject_tag_suggestion(self, suggestion_id: str):
        for s in self.suggested_tags:
            if s["id"] == suggestion_id and s["status"] == "pending":
                s["status"] = "rejected"
                return rx.toast.info("Tag suggestion rejected.")

    @rx.event
    async def handle_submit(self, form_data: dict):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return rx.toast.error("You must be logged in to report a bug.")
        if form_data.get("new_tag_name"):
            self.new_tag_name = form_data["new_tag_name"]
        title = form_data.get("title", "").strip()
        how_to_reproduce = form_data.get("how_to_reproduce", "").strip()
        what_happened = form_data.get("what_happened", "").strip()
        what_should_happen = form_data.get("what_should_happen", "").strip()
        if not title or not how_to_reproduce or (not what_happened):
            return rx.toast.error(
                "Title, How to Reproduce, and What Happened are required."
            )
        new_bug: BugData = {
            "id": str(uuid.uuid4()),
            "game_id": self.current_game_id,
            "title": title,
            "description": what_happened,
            "how_to_reproduce": how_to_reproduce,
            "steps_to_reproduce": how_to_reproduce,
            "what_happened": what_happened,
            "what_should_happen": what_should_happen,
            "severity": form_data.get("severity", "medium"),
            "status": "open",
            "reporter_name": auth.current_user["username"],
            "reporter_id": auth.current_user["id"],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "tag_ids": self.selected_tag_ids.copy(),
            "is_archived": False,
        }
        self.bugs.append(new_bug)
        self.selected_tag_ids = []
        self.show_report_form = False
        self.new_tag_name = ""
        return rx.toast.success("Bug reported successfully!")

    @rx.event
    def archive_bug(self, bug_id: str):
        for b in self.bugs:
            if b["id"] == bug_id:
                b["is_archived"] = True
                return rx.toast.success("Bug archived.")

    @rx.event
    def archive_bug_and_redirect(self, bug_id: str):
        for b in self.bugs:
            if b["id"] == bug_id:
                b["is_archived"] = True
                rx.toast.success("Bug archived.")
                return rx.redirect(f"/game/{self.current_game_id}")

    @rx.event
    def restore_bug(self, bug_id: str):
        for b in self.bugs:
            if b["id"] == bug_id:
                b["is_archived"] = False
                return rx.toast.success("Bug restored.")

    @rx.event
    def permanent_delete_bug(self, bug_id: str):
        self.bugs = [b for b in self.bugs if b["id"] != bug_id]
        return rx.toast.success("Bug permanently deleted.")

    @rx.event
    def vote_solution(self, bug_id: str, sol_id: str, delta: int):
        if bug_id in self.solutions:
            for sol in self.solutions[bug_id]:
                if sol["id"] == sol_id:
                    if delta > 0:
                        sol["upvotes"] += 1
                    else:
                        sol["downvotes"] += 1
                    break

    @rx.event
    def add_solution(self, bug_id: str, form_data: dict):
        if not form_data.get("content"):
            return rx.toast.error("Solution content is required")
        content = form_data["content"]
        new_sol: SolutionData = {
            "id": str(uuid.uuid4()),
            "bug_id": bug_id,
            "author_name": form_data.get("author", "Anonymous"),
            "content": content,
            "parsed_content": parse_bbcode(content),
            "is_workaround": bool(form_data.get("is_workaround", False)),
            "upvotes": 0,
            "downvotes": 0,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        if bug_id not in self.solutions:
            self.solutions[bug_id] = []
        self.solutions[bug_id].append(new_sol)
        return rx.toast.success("Solution added!")

    @rx.event
    async def rate_workaround(self, solution_id: str, bug_id: str, rating: int):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return rx.toast.error("You must be logged in to rate workarounds.")
        new_rating: WorkaroundRatingData = {
            "id": str(uuid.uuid4()),
            "solution_id": solution_id,
            "bug_id": bug_id,
            "rater_name": auth.current_user["username"],
            "rating": rating,
        }
        if solution_id not in self.workaround_ratings:
            self.workaround_ratings[solution_id] = []
        existing = next(
            (
                r
                for r in self.workaround_ratings[solution_id]
                if r["rater_name"] == new_rating["rater_name"]
            ),
            None,
        )
        if existing:
            existing["rating"] = rating
            return rx.toast.success("Workaround rating updated.")
        else:
            self.workaround_ratings[solution_id].append(new_rating)
            return rx.toast.success("Workaround rated.")

    @rx.event
    def add_rating(self, bug_id: str, rater: str, freq: int, crit: int):
        if not rater:
            return rx.toast.error("Please enter your name")
        new_rating: RatingData = {
            "id": str(uuid.uuid4()),
            "bug_id": bug_id,
            "rater_name": rater,
            "frequency_rating": freq,
            "criticality_rating": crit,
        }
        if bug_id not in self.ratings:
            self.ratings[bug_id] = []
        self.ratings[bug_id].append(new_rating)
        return rx.toast.success("Rating submitted!")

    @rx.event
    def set_filter(self, key: str, value: str):
        if key == "severity":
            self.severity_filter = value
        elif key == "status":
            self.status_filter = value
        elif key == "platform":
            self.platform_filter = value
        elif key == "mode":
            self.mode_filter = value
        elif key == "bugtype":
            self.bugtype_filter = value
        elif key == "tag":
            self.tag_filter = value
        elif key == "sort":
            self.sort_by = value

    @rx.event
    def get_tag_by_id(self, tag_id: str) -> TagData:
        for tag in self.tags:
            if tag["id"] == tag_id:
                return tag
        return {"id": "0", "name": "Unknown", "color": "gray"}


from app.utils.bbcode import parse_bbcode


class BugDetailState(rx.State):
    current_bug: Optional[BugData] = None
    current_game_id: str = ""
    frequency_input: int = 0
    criticality_input: int = 0
    editing_bug: bool = False
    edit_title: str = ""
    edit_how_to_reproduce: str = ""
    edit_what_happened: str = ""
    edit_what_should_happen: str = ""
    editing_solution_id: str = ""
    edit_solution_content: str = ""

    @rx.event
    def start_edit_bug(self):
        if self.current_bug:
            self.edit_title = self.current_bug["title"]
            self.edit_how_to_reproduce = self.current_bug["how_to_reproduce"]
            self.edit_what_happened = self.current_bug["what_happened"]
            self.edit_what_should_happen = self.current_bug["what_should_happen"]
            self.editing_bug = True

    @rx.event
    def cancel_edit_bug(self):
        self.editing_bug = False

    @rx.event
    async def save_bug_edit(self):
        if not self.current_bug:
            return
        from app.states.bug_state import BugState

        parent = await self.get_state(BugState)
        for b in parent.bugs:
            if b["id"] == self.current_bug["id"]:
                b["title"] = self.edit_title
                b["how_to_reproduce"] = self.edit_how_to_reproduce
                b["steps_to_reproduce"] = self.edit_how_to_reproduce
                b["what_happened"] = self.edit_what_happened
                b["what_should_happen"] = self.edit_what_should_happen
                b["updated_at"] = datetime.now(timezone.utc).isoformat()
                self.current_bug = b.copy()
                break
        self.editing_bug = False
        return rx.toast.success("Bug report updated!")

    @rx.var
    def parsed_how_to_reproduce(self) -> str:
        return (
            parse_bbcode(self.current_bug["how_to_reproduce"])
            if self.current_bug
            else ""
        )

    @rx.var
    def parsed_what_happened(self) -> str:
        return (
            parse_bbcode(self.current_bug["what_happened"]) if self.current_bug else ""
        )

    @rx.var
    def parsed_what_should_happen(self) -> str:
        return (
            parse_bbcode(self.current_bug["what_should_happen"])
            if self.current_bug
            else ""
        )

    @rx.var
    def parsed_steps_to_reproduce(self) -> str:
        return (
            parse_bbcode(self.current_bug["steps_to_reproduce"])
            if self.current_bug
            else ""
        )

    @rx.var
    def bug_not_found(self) -> bool:
        return self.current_bug is None

    @rx.event
    async def load_bug(self):
        bug_id = self.router.page.params.get("bug_id", "")
        self.current_game_id = self.router.page.params.get("game_id", "")
        from app.states.bug_state import BugState

        parent_state = await self.get_state(BugState)
        self.current_bug = None
        for bug in parent_state.bugs:
            if bug["id"] == bug_id:
                self.current_bug = bug
                break

    @rx.var
    async def current_solutions(self) -> list[SolutionData]:
        if not self.current_bug:
            return []
        from app.states.bug_state import BugState

        parent = await self.get_state(BugState)
        sols = parent.solutions.get(self.current_bug["id"], [])
        return sorted(sols, key=lambda s: s["upvotes"] - s["downvotes"], reverse=True)

    @rx.var
    async def average_ratings(self) -> dict[str, str | int | list[int]]:
        if not self.current_bug:
            return {
                "freq": "0.0",
                "crit": "0.0",
                "count": 0,
                "freq_dist": [0, 0, 0, 0, 0],
                "crit_dist": [0, 0, 0, 0, 0],
            }
        from app.states.bug_state import BugState

        parent = await self.get_state(BugState)
        stats = parent.bug_rating_stats.get(self.current_bug["id"], {})
        if not stats.get("has_ratings", False):
            return {
                "freq": "0.0",
                "crit": "0.0",
                "count": 0,
                "freq_dist": [0] * 5,
                "crit_dist": [0] * 5,
            }
        return {
            "freq": str(stats["avg_freq"]),
            "crit": str(stats["avg_crit"]),
            "count": stats["count"],
            "freq_dist": stats["freq_dist"],
            "crit_dist": stats["crit_dist"],
        }

    @rx.event
    async def rate_frequency(self, value: int):
        self.frequency_input = value
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            yield rx.toast.error("Please log in to rate")
            return
        from app.states.bug_state import BugState

        parent = await self.get_state(BugState)
        bug_id = self.current_bug["id"]
        rater = auth.current_user["username"]
        ratings = parent.ratings.get(bug_id, [])
        existing = next((r for r in ratings if r["rater_name"] == rater), None)
        if existing:
            existing["frequency_rating"] = value
            yield rx.toast.success("Rating updated")
            return
        else:
            yield BugState.add_rating(bug_id, rater, value, self.criticality_input)

    @rx.event
    async def rate_criticality(self, value: int):
        self.criticality_input = value
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            yield rx.toast.error("Please log in to rate")
            return
        from app.states.bug_state import BugState

        parent = await self.get_state(BugState)
        bug_id = self.current_bug["id"]
        rater = auth.current_user["username"]
        ratings = parent.ratings.get(bug_id, [])
        existing = next((r for r in ratings if r["rater_name"] == rater), None)
        if existing:
            existing["criticality_rating"] = value
            yield rx.toast.success("Rating updated")
            return
        else:
            yield BugState.add_rating(bug_id, rater, self.frequency_input, value)

    @rx.event
    async def submit_solution(self, form_data: dict):
        if not self.current_bug:
            return
        from app.states.bug_state import BugState

        yield BugState.add_solution(self.current_bug["id"], form_data)