"""AI Answer vs. AI Training Crawler Access Analyzer (RFC 9309 group-aware).

Separates retrieval/answer crawlers (critical for Search & AI citations) from
model-training crawlers (legitimate opt-out choice) so audits never mis-penalize
sites that intentionally block training bots while keeping AI search open.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

ANSWER_CRAWLERS: tuple[str, ...] = (
    "Googlebot",
    "Bingbot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "Claude-SearchBot",
    "Claude-User",
    "PerplexityBot",
    "Perplexity-User",
)

TRAINING_CRAWLERS: tuple[str, ...] = (
    "GPTBot",
    "ClaudeBot",
    "Google-Extended",
    "CCBot",
)


@dataclass(frozen=True)
class RobotsRule:
    rule_type: str  # "allow" or "disallow"
    path: str


@dataclass
class RobotsGroup:
    agents: list[str] = field(default_factory=list)
    rules: list[RobotsRule] = field(default_factory=list)


@dataclass
class CrawlerAccessReport:
    blocked_answer_crawlers: list[str] = field(default_factory=list)
    allowed_answer_crawlers: list[str] = field(default_factory=list)
    blocked_training_crawlers: list[str] = field(default_factory=list)
    wildcard_root_blocked: bool = False
    answer_access_score: int = 100

    def to_dict(self) -> dict[str, Any]:
        return {
            "blocked_answer_crawlers": self.blocked_answer_crawlers,
            "allowed_answer_crawlers": self.allowed_answer_crawlers,
            "blocked_training_crawlers": self.blocked_training_crawlers,
            "wildcard_root_blocked": self.wildcard_root_blocked,
            "answer_access_score": self.answer_access_score,
            "ok": len(self.blocked_answer_crawlers) == 0,
        }


def _parse_groups(robots_txt: str) -> list[RobotsGroup]:
    groups: list[RobotsGroup] = []
    current = RobotsGroup()
    saw_rule = False

    for raw_line in (robots_txt or "").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        field_name, value = (part.strip() for part in line.split(":", 1))
        field_lc = field_name.lower()

        if field_lc == "user-agent":
            if saw_rule and current.agents:
                groups.append(current)
                current = RobotsGroup()
                saw_rule = False
            if value:
                current.agents.append(value.lower())
        elif field_lc in ("disallow", "allow"):
            saw_rule = True
            current.rules.append(RobotsRule(rule_type=field_lc, path=value))

    if current.agents:
        groups.append(current)
    return groups


def _is_path_blocked(groups: list[RobotsGroup], bot_name: str, target_path: str = "/") -> bool:
    bot_lc = bot_name.lower()
    matched_rules: list[RobotsRule] = []
    for g in groups:
        if bot_lc in g.agents:
            matched_rules.extend(g.rules)
    if not matched_rules:
        for g in groups:
            if "*" in g.agents:
                matched_rules.extend(g.rules)
    if not matched_rules:
        return False

    best_len = -1
    best_type = "allow"
    for rule in matched_rules:
        if not rule.path:
            continue
        if target_path.startswith(rule.path):
            rule_len = len(rule.path)
            if rule_len > best_len or (rule_len == best_len and rule.rule_type == "allow"):
                best_len = rule_len
                best_type = rule.rule_type
    return best_len > 0 and best_type == "disallow"


def analyze_robots_crawler_access(
    robots_txt: str,
    target_path: str = "/",
) -> CrawlerAccessReport:
    """Audit robots.txt for AI Answer vs. Training crawler accessibility."""
    groups = _parse_groups(robots_txt)
    blocked_answer: list[str] = []
    allowed_answer: list[str] = []
    for bot in ANSWER_CRAWLERS:
        if _is_path_blocked(groups, bot, target_path=target_path):
            blocked_answer.append(bot)
        else:
            allowed_answer.append(bot)

    blocked_training = [
        bot for bot in TRAINING_CRAWLERS if _is_path_blocked(groups, bot, target_path=target_path)
    ]

    total = len(ANSWER_CRAWLERS)
    score = int(round(((total - len(blocked_answer)) / total) * 100)) if total else 100

    return CrawlerAccessReport(
        blocked_answer_crawlers=blocked_answer,
        allowed_answer_crawlers=allowed_answer,
        blocked_training_crawlers=blocked_training,
        wildcard_root_blocked=_is_path_blocked(groups, "*", target_path=target_path),
        answer_access_score=score,
    )
