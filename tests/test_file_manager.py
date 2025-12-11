import pytest
import os
import tempfile
import json
from backend.utils.file_manager import read_json, write_json, ensure_file_exists

def test_write_and_read_json():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, 'test.json')
        data = {'key': 'value', 'number': 42}
        write_json(path, data)
        read_data = read_json(path)
        assert read_data == data

def test_ensure_file_exists_creates_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, 'new.json')
        default_data = [{'id': '1', 'name': 'test'}]
        ensure_file_exists(path, default_data)
        assert os.path.exists(path)
        data = read_json(path)
        assert data == default_data

def test_ensure_file_exists_does_not_overwrite_existing():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, 'existing.json')
        existing_data = {'existing': True}
        write_json(path, existing_data)
        ensure_file_exists(path, [{'new': 'data'}])
        data = read_json(path)
        assert data == existing_data