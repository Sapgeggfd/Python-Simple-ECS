resources: set[Resource] = set()


class Resource:
    def __init__(self):
        resources.add(self)
