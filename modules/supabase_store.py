"""Supabase authentication and per-user dataset/settings persistence."""

import os
from uuid import uuid4

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError
from supabase import create_client


DATASET_BUCKET = "salespulse-datasets"


def create_supabase_client():
    """Create a client when Supabase credentials are configured."""
    try:
        config = st.secrets["supabase"]
    except (KeyError, StreamlitSecretNotFoundError):
        config = {}

    url = config.get("url") or os.environ.get("SUPABASE_URL")
    key = config.get("anon_key") or os.environ.get("SUPABASE_ANON_KEY")
    if not url or not key:
        return None
    return create_client(url, key)


def list_saved_datasets(client, user_id: str) -> list:
    """Return the signed-in user's uploaded dataset objects."""
    response = client.storage.from_(DATASET_BUCKET).list(user_id)
    return [
        {
            "name": item["name"].split("_", 1)[-1],
            "path": f"{user_id}/{item['name']}",
        }
        for item in response
        if item.get("name")
    ]


def save_dataset(client, user_id: str, filename: str, content: bytes) -> str:
    """Upload a dataset under a user-scoped private Storage path."""
    safe_name = os.path.basename(filename.replace("\\", "/"))
    path = f"{user_id}/{uuid4().hex}_{safe_name}"
    content_type = (
        "text/csv" if safe_name.lower().endswith(".csv")
        else "application/vnd.ms-excel" if safe_name.lower().endswith(".xls")
        else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    client.storage.from_(DATASET_BUCKET).upload(
        path,
        content,
        file_options={"content-type": content_type, "upsert": "false"},
    )
    return path


def download_dataset(client, path: str) -> bytes:
    """Download a dataset using the authenticated user's Storage permissions."""
    return client.storage.from_(DATASET_BUCKET).download(path)


def load_user_preferences(client, user_id: str) -> dict:
    """Load saved dashboard preferences for one user."""
    response = (
        client.table("user_preferences")
        .select("analysis_scope, dataset_name, date_start, date_end")
        .eq("user_id", user_id)
        .limit(1)
        .execute()
    )
    return response.data[0] if response.data else {}


def save_user_preferences(
    client,
    user_id: str,
    analysis_scope: str,
    dataset_name: str,
    date_start: str,
    date_end: str,
) -> None:
    """Save dashboard preferences for the signed-in user."""
    client.table("user_preferences").upsert(
        {
            "user_id": user_id,
            "analysis_scope": analysis_scope,
            "dataset_name": dataset_name,
            "date_start": date_start,
            "date_end": date_end,
        },
        on_conflict="user_id",
    ).execute()
