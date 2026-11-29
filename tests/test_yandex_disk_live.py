import os
from uuid import uuid4

import pytest

from yandex_disk import YandexDisk


pytestmark = pytest.mark.live


@pytest.fixture
def disk():
    token = os.getenv('YANDEX_DISK_TOKEN')
    if not token:
        pytest.skip('Укажите YANDEX_DISK_TOKEN')
    return YandexDisk(token)


@pytest.fixture
def folder_path(disk):
    path = f'disk:/pytest_{uuid4().hex}'
    yield path
    disk.delete_folder(path)


def test_create_and_find_folder(disk, folder_path):
    created = disk.create_folder(folder_path)
    assert created.status_code == 201

    folder = disk.get_folder(folder_path)
    assert folder.status_code == 200
    assert folder.json()['type'] == 'dir'

    root = disk.get_folder('disk:/')
    assert root.status_code == 200
    names = [item['name'] for item in root.json()['_embedded']['items']]
    assert folder_path.split('/')[-1] in names


def test_duplicate_folder(disk, folder_path):
    first = disk.create_folder(folder_path)
    second = disk.create_folder(folder_path)

    assert first.status_code == 201
    assert second.status_code == 409


def test_missing_path(disk):
    response = disk.create_folder(None)
    assert response.status_code == 400


def test_without_authorization(disk):
    response = YandexDisk('').create_folder(f'disk:/pytest_{uuid4().hex}')
    assert response.status_code == 401
