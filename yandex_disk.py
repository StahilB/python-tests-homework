import requests


API_URL = 'https://cloud-api.yandex.net/v1/disk/resources'
TIMEOUT = 15


class YandexDisk:
    def __init__(self, token):
        self.headers = {'Authorization': f'OAuth {token}'} if token else {}

    def create_folder(self, path):
        params = {'path': path} if path is not None else {}
        return requests.put(API_URL, headers=self.headers, params=params, timeout=TIMEOUT)

    def get_folder(self, path, limit=1000):
        return requests.get(
            API_URL,
            headers=self.headers,
            params={'path': path, 'limit': limit},
            timeout=TIMEOUT,
        )

    def delete_folder(self, path):
        return requests.delete(
            API_URL,
            headers=self.headers,
            params={'path': path, 'permanently': 'true'},
            timeout=TIMEOUT,
        )
