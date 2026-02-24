from requests import get


class ManagerRequests(object):

    def getData(self, url):
        return get(url).json()
