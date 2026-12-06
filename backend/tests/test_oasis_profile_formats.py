"""OASIS 人设文件输出格式契约。

Twitter 侧输出 CSV，Reddit 侧输出包含详细人设字段的 JSON。
这两份文件会被 OASIS 子进程直接读取，字段缺失会导致模拟启动失败，
因此这里锁定字段集合而不是只做冒烟打印。
"""

import csv
import json

import pytest

from app.services.oasis_profile_generator import (
    OasisAgentProfile,
    OasisProfileGenerator,
)


@pytest.fixture
def profiles():
    return [
        OasisAgentProfile(
            user_id=0,
            user_name="test_user_123",
            name="Test User",
            bio="A test user for validation",
            persona="Test User is an enthusiastic participant in social discussions.",
            karma=1500,
            friend_count=100,
            follower_count=200,
            statuses_count=500,
            age=25,
            gender="male",
            mbti="INTJ",
            country="China",
            profession="Student",
            interested_topics=["Technology", "Education"],
            source_entity_uuid="test-uuid-123",
            source_entity_type="Student",
        ),
        OasisAgentProfile(
            user_id=1,
            user_name="org_official_456",
            name="Official Organization",
            bio="Official account for Organization",
            persona="An institutional account that communicates official positions.",
            karma=5000,
            friend_count=50,
            follower_count=10000,
            statuses_count=200,
            profession="Organization",
            interested_topics=["Public Policy", "Announcements"],
            source_entity_uuid="test-uuid-456",
            source_entity_type="University",
        ),
    ]


@pytest.fixture
def generator():
    # 只测序列化，不触发 __init__ 的 LLM 客户端构建。
    return OasisProfileGenerator.__new__(OasisProfileGenerator)


# OASIS Twitter CSV 使用一组精简列名（不是内部字段名）。
TWITTER_REQUIRED_FIELDS = {
    "user_id",
    "name",
    "username",
    "user_char",
    "description",
}

# Reddit JSON 带 user_id 与结构化人设字段。
REDDIT_REQUIRED_FIELDS = {"user_id", "username", "name", "bio", "persona"}
REDDIT_OPTIONAL_FIELDS = {
    "age",
    "gender",
    "mbti",
    "country",
    "profession",
    "interested_topics",
}


def test_twitter_csv_contains_required_columns(tmp_path, generator, profiles):
    path = tmp_path / "twitter_profiles.csv"
    generator._save_twitter_csv(profiles, str(path))

    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    assert len(rows) == len(profiles)
    assert TWITTER_REQUIRED_FIELDS <= set(rows[0])


def test_twitter_csv_preserves_user_ids(tmp_path, generator, profiles):
    path = tmp_path / "twitter_profiles.csv"
    generator._save_twitter_csv(profiles, str(path))

    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    assert [int(row["user_id"]) for row in rows] == [0, 1]
    assert [row["username"] for row in rows] == ["test_user_123", "org_official_456"]


def test_reddit_json_contains_required_and_optional_fields(tmp_path, generator, profiles):
    path = tmp_path / "reddit_profiles.json"
    generator._save_reddit_json(profiles, str(path))

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    assert len(data) == len(profiles)
    entry = data[0]
    assert REDDIT_REQUIRED_FIELDS <= set(entry)
    # 详细人设字段是 Reddit 侧区别于 Twitter 的关键，必须完整落盘。
    assert REDDIT_OPTIONAL_FIELDS <= set(entry)


def test_reddit_json_reports_user_id(tmp_path, generator, profiles):
    path = tmp_path / "reddit_profiles.json"
    generator._save_reddit_json(profiles, str(path))

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    assert [int(item["user_id"]) for item in data] == [0, 1]
