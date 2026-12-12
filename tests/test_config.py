from __future__ import annotations

import pytest

from voice_agent.config import ConfigError, load_config, mask_secret


def test_defaults_only_need_openai_key(base_env):
    cfg = load_config(base_env)
    cfg.validate()
    assert cfg.required_providers() == {"openai"}
    assert cfg.language == "vi"
    assert cfg.model_for("llm") == "gpt-4.1-mini"


def test_missing_key_for_selected_provider_is_reported(base_env):
    env = {**base_env, "LLM_PROVIDER": "anthropic"}
    with pytest.raises(ConfigError, match="ANTHROPIC_API_KEY"):
        load_config(env).validate()


def test_placeholder_key_counts_as_missing(base_env):
    env = {**base_env, "OPENAI_API_KEY": "sk-replace_me"}
    with pytest.raises(ConfigError, match="OPENAI_API_KEY"):
        load_config(env).validate()


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("LLM_TEMPERATURE", "5"),
        ("TTS_SPEED", "0"),
        ("VAD_STOP_SECS", "10"),
        ("VAD_CONFIDENCE", "1.5"),
        ("LLM_PROVIDER", "unknown"),
        ("STT_PROVIDER", "whisper-local"),
    ],
)
def test_out_of_range_or_unknown_values_rejected(base_env, name, value):
    with pytest.raises(ConfigError, match=name):
        load_config({**base_env, name: value}).validate()


def test_non_numeric_value_is_a_config_error(base_env):
    with pytest.raises(ConfigError, match="LLM_MAX_TOKENS"):
        load_config({**base_env, "LLM_MAX_TOKENS": "nhiều"})


def test_all_errors_reported_together(base_env):
    env = {**base_env, "LLM_TEMPERATURE": "9", "TTS_SPEED": "9"}
    with pytest.raises(ConfigError) as exc:
        load_config(env).validate()
    assert "LLM_TEMPERATURE" in str(exc.value) and "TTS_SPEED" in str(exc.value)


def test_cartesia_requires_uuid_voice(base_env):
    env = {
        **base_env,
        "TTS_PROVIDER": "cartesia",
        "CARTESIA_API_KEY": "ck-xyz",
        "TTS_VOICE": "coral",
    }
    with pytest.raises(ConfigError, match="UUID"):
        load_config(env).validate()


@pytest.mark.parametrize(("raw", "expected"), [("false", False), ("0", False), ("true", True)])
def test_interruptions_flag(base_env, raw, expected):
    assert load_config({**base_env, "ALLOW_INTERRUPTIONS": raw}).allow_interruptions is expected


def test_summary_never_leaks_api_key(base_env):
    cfg = load_config(base_env)
    rendered = repr(cfg) + str(cfg.summary())
    assert base_env["OPENAI_API_KEY"] not in rendered
    assert mask_secret("sk-replace_me") == "<chưa đặt>"


def test_gemini_live_only_needs_gemini_key(base_env):
    env = {
        **base_env,
        "PIPELINE_MODE": "gemini-live",
        "GEMINI_API_KEY": "gm-test-not-a-real-key",
        "OPENAI_API_KEY": "sk-replace_me",
    }
    cfg = load_config(env)
    cfg.validate()
    assert cfg.pipeline_mode == "gemini-live"
    assert cfg.required_providers() == {"gemini"}
    assert cfg.model_for("llm") == "models/gemini-3.8-live"


def test_gemini_live_respects_explicit_llm_model(base_env):
    env = {
        **base_env,
        "PIPELINE_MODE": "gemini-live",
        "GEMINI_API_KEY": "gm-test-not-a-real-key",
        "LLM_MODEL": "models/gemini-2.5-flash-native-audio-preview",
    }
    cfg = load_config(env)
    assert cfg.model_for("llm") == "models/gemini-2.5-flash-native-audio-preview"


@pytest.mark.parametrize("bad_key", ["", "replace_me", "sk-replace_me"])
def test_gemini_live_missing_or_placeholder_key_rejected(base_env, bad_key):
    env = {**base_env, "PIPELINE_MODE": "gemini-live", "GEMINI_API_KEY": bad_key}
    with pytest.raises(ConfigError, match="GEMINI_API_KEY"):
        load_config(env).validate()


def test_invalid_pipeline_mode_rejected(base_env):
    with pytest.raises(ConfigError, match="PIPELINE_MODE"):
        load_config({**base_env, "PIPELINE_MODE": "realtime"}).validate()


def test_gemini_live_skips_cascade_provider_checks(base_env):
    env = {
        **base_env,
        "PIPELINE_MODE": "gemini-live",
        "GEMINI_API_KEY": "gm-test-not-a-real-key",
        "OPENAI_API_KEY": "",
        "TTS_PROVIDER": "cartesia",
        "TTS_VOICE": "Charon",
    }
    cfg = load_config(env)
    cfg.validate()


def test_gemini_live_summary_masks_key_and_omits_cascade_fields(base_env):
    env = {
        **base_env,
        "PIPELINE_MODE": "gemini-live",
        "GEMINI_API_KEY": "gm-test-not-a-real-key",
        "OPENAI_API_KEY": "",
        "TTS_VOICE": "",
    }
    cfg = load_config(env)
    summary = cfg.summary()
    rendered = repr(cfg) + str(summary)
    assert summary["pipeline"] == "gemini-live"
    assert "Charon" in summary["live"]
    assert "GEMINI_API_KEY" in summary
    assert env["GEMINI_API_KEY"] not in rendered
    assert "stt" not in summary
    assert "tts" not in summary
    assert "OPENAI_API_KEY" not in summary
