"""
Module: history_manager.py
Purpose: Persist and retrieve analysis history sessions using a JSON store.
Records: timestamp, dataset name, KPIs, date range, insights, and analysis scope.
"""

import hashlib
import json
import os
from datetime import datetime
from typing import List, Optional


HISTORY_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs", "user_history")


def _history_file(user_id: str) -> str:
    if not user_id:
        raise ValueError("A signed-in user ID is required for analysis history.")
    user_key = hashlib.sha256(user_id.encode("utf-8")).hexdigest()
    return os.path.join(HISTORY_DIR, f"{user_key}.json")


def _load_store(user_id: str) -> list:
    """Load history JSON file. Returns empty list if file doesn't exist."""
    history_file = _history_file(user_id)
    os.makedirs(os.path.dirname(history_file), exist_ok=True)
    if os.path.exists(history_file):
        try:
            with open(history_file, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def _save_store(user_id: str, store: list):
    """Persist history list to JSON file."""
    history_file = _history_file(user_id)
    os.makedirs(os.path.dirname(history_file), exist_ok=True)
    with open(history_file, "w") as f:
        json.dump(store, f, indent=2, default=str)


def save_session(
    user_id: str,
    dataset_name: str,
    total_rows: int,
    date_range: str,
    num_products: int,
    num_areas: int,
    total_revenue: float,
    total_units: int,
    best_season: str,
    top_area: str,
    insights_count: int,
    high_priority_count: int,
    filter_used: str,
    insights_text: str,
) -> str:
    """
    Save a completed analysis session to history.
    Returns the session ID.
    """
    store      = _load_store(user_id)
    session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    record = {
        "session_id":         session_id,
        "timestamp":          datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "dataset_name":       dataset_name,
        "total_rows":         total_rows,
        "date_range":         date_range,
        "num_products":       num_products,
        "num_areas":          num_areas,
        "total_revenue":      round(total_revenue, 2),
        "total_units":        total_units,
        "best_season":        best_season,
        "top_area":           top_area,
        "insights_count":     insights_count,
        "high_priority_count":high_priority_count,
        "filter_used":        filter_used,
        "insights_text":      insights_text,
    }
    store.append(record)
    _save_store(user_id, store)
    return session_id


def load_history(user_id: str) -> List[dict]:
    """Return all sessions, newest first."""
    return list(reversed(_load_store(user_id)))


def delete_session(user_id: str, session_id: str):
    """Remove a session by ID."""
    store  = _load_store(user_id)
    store  = [s for s in store if s["session_id"] != session_id]
    _save_store(user_id, store)


def clear_all(user_id: str):
    """Wipe all history."""
    _save_store(user_id, [])


def get_session(user_id: str, session_id: str) -> Optional[dict]:
    """Fetch a single session by ID."""
    for s in _load_store(user_id):
        if s["session_id"] == session_id:
            return s
    return None
