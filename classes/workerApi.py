from classes.managerRequests import ManagerRequests


class WorkerApi(object):

    api = None

    def __init__(self):
        self.api = ManagerRequests()

    def getRouters(self):
        return self.api.getData("https://swapi.dev/api")

    def getPeople(self):
        peopleRouter = self.getRouters()["people"]
        print(peopleRouter)

    def start(self):
        self.getPeople()
