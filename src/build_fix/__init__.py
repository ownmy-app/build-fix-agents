"""build-fix - auto-repair TypeScript/JS build errors."""
from .fixer import apply_build_fix, preview_source, unified_diff
from .agents import get_all_agents, AgentEdit, AgentResult, BaseAgent

__all__ = [
    "apply_build_fix", "preview_source", "unified_diff",
    "get_all_agents", "AgentEdit", "AgentResult", "BaseAgent",
]
__version__ = "0.1.4"
