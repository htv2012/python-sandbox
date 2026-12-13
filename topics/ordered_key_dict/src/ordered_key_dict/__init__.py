import collections.abc


class OrderedKeyDict(collections.abc.Mapping):
    def __init__(self):
        self.keys = []
        self.data = {}

    def __len__(self):
        return len(self.keys)

    def __iter__(self):
        return iter(self.keys)

    def __getitem__(self, key):
        pass

    def __setitem__(self, key, value):
        pass

    def __delitem__(self, key):
        pass
