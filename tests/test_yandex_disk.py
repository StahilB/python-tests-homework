from unittest.mock import Mock

import pytest

from yandex_disk import API_URL, TIMEOUT, YandexDisk


def test_create_folder_success(monkeypatch):
    status_code = 201
    fake_response = Mock(status_code=status_code)
    put = Mock(return_value=fake_response)
    monkeypatch.setattr('yandex_disk.requests.put', put)

    disk = YandexDisk('test-token')
    result = disk.create_folder('disk:/test_folder')

    assert result.status_code == status_code
    put.assert_called_once_with(
        API_URL,
        headers={'Authorization': 'OAuth test-token'},
        params={'path': 'disk:/test_folder'},
        timeout=TIMEOUT,
    )


@pytest.mark.parametrize('status_code', [400, 401, 409])
def test_create_folder_errors(monkeypatch, status_code):
    fake_response = Mock(status_code=status_code)
    monkeypatch.setattr('yandex_disk.requests.put', Mock(return_value=fake_response))

    response = YandexDisk('test-token').create_folder('disk:/test_folder')

    assert response.status_code == status_code


def test_folder_in_list(monkeypatch):
    fake_response = Mock(status_code=200)
    fake_response.json.return_value = {
        '_embedded': {
            'items': [
                {'name': 'Documents', 'type': 'dir'},
                {'name': 'test_folder', 'type': 'dir'},
            ]
        }
    }
    get = Mock(return_value=fake_response)
    monkeypatch.setattr('yandex_disk.requests.get', get)

    response = YandexDisk('test-token').get_folder('disk:/')
    names = [item['name'] for item in response.json()['_embedded']['items']]

    assert response.status_code == 200
    assert 'test_folder' in names
    get.assert_called_once_with(
        API_URL,
        headers={'Authorization': 'OAuth test-token'},
        params={'path': 'disk:/', 'limit': 1000},
        timeout=TIMEOUT,
    )


def test_create_folder_without_path(monkeypatch):
    put = Mock(return_value=Mock(status_code=400))
    monkeypatch.setattr('yandex_disk.requests.put', put)

    response = YandexDisk('test-token').create_folder(None)

    assert response.status_code == 400
    assert put.call_args.kwargs['params'] == {}


def test_delete_folder(monkeypatch):
    delete = Mock(return_value=Mock(status_code=204))
    monkeypatch.setattr('yandex_disk.requests.delete', delete)

    response = YandexDisk('test-token').delete_folder('disk:/test_folder')

    assert response.status_code == 204
    delete.assert_called_once_with(
        API_URL,
        headers={'Authorization': 'OAuth test-token'},
        params={'path': 'disk:/test_folder', 'permanently': 'true'},
        timeout=TIMEOUT,
    )
