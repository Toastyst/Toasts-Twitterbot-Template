import pytest
from unittest.mock import patch, MagicMock
from datetime import datetime, timezone
import json
import os
import tempfile
from TwitterBotTemplate import (
    Config, load_config, init_db, get_last_check, update_last_check,
    fetch_data, generate_tweet, post_tweet
)

@pytest.fixture
def config():
    return Config(
        twitter={'consumer_key': 'ck', 'consumer_secret': 'cs', 'access_token': 'at', 'access_secret': 'as'},
        ollama={'host': 'http://localhost:11434/api/generate', 'model': 'llama3'}
    )

def test_load_config():
    data = {
        'twitter': {'consumer_key': 'ck', 'consumer_secret': 'cs', 'access_token': 'at', 'access_secret': 'as'},
        'ollama': {'host': 'http://localhost:11434/api/generate', 'model': 'llama3'}
    }
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        f.flush()
        config = load_config(f.name)
    os.unlink(f.name)
    assert config.ollama['model'] == 'llama3'

def test_load_config_xquik_backend():
    data = {
        'post_backend': 'xquik',
        'xquik': {'api_key': 'xq_key'},
        'ollama': {'host': 'http://localhost:11434/api/generate', 'model': 'llama3'}
    }
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(data, f)
        f.flush()
        config = load_config(f.name)
    os.unlink(f.name)
    assert config.post_backend == 'xquik'

def test_db_functions():
    with tempfile.NamedTemporaryFile(delete=False) as f:
        db_path = f.name
    init_db(db_path)
    assert get_last_check(db_path) is None
    now = datetime.now(timezone.utc)
    update_last_check(db_path, now)
    assert get_last_check(db_path) == now
    os.unlink(db_path)

@patch('TwitterBotTemplate.requests.get')
def test_fetch_data(mock_get):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {'temp': 20}
    mock_get.return_value = mock_resp
    data = fetch_data('http://example.com')
    assert data == '{"temp": 20}'

@patch('TwitterBotTemplate.requests.post')
def test_generate_tweet(mock_post, config):
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {'response': 'Test tweet'}
    mock_post.return_value = mock_resp
    tweet = generate_tweet(config)
    assert tweet == 'Test tweet'

@patch('requests_oauthlib.OAuth1Session')
def test_post_tweet(mock_oauth_class, config):
    mock_oauth = MagicMock()
    mock_resp = MagicMock()
    mock_resp.status_code = 201
    mock_resp.json.return_value = {'data': {'id': '123'}}
    mock_oauth.post.return_value = mock_resp
    mock_oauth_class.return_value = mock_oauth
    tweet_id = post_tweet('test', config)
    assert tweet_id == '123'
    mock_oauth.post.assert_called_once_with('https://api.twitter.com/2/tweets', json={'text': 'test'})

@patch('TwitterBotTemplate.requests.post')
def test_post_tweet_xquik(mock_post, config):
    config.post_backend = 'xquik'
    config.xquik = {
        'api_key': 'xq_key',
        'api_url': 'https://xquik.example/api/v1/x/tweets'
    }
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {'tweetId': '456'}
    mock_post.return_value = mock_resp
    tweet_id = post_tweet('test', config)
    assert tweet_id == '456'
    mock_post.assert_called_once_with(
        'https://xquik.example/api/v1/x/tweets',
        headers={'x-api-key': 'xq_key', 'Content-Type': 'application/json'},
        json={'text': 'test'},
        timeout=30
    )
