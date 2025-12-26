class Observer:
    def update(self, state):
        print("состояние:", state)


class Subject:
    def __init__(self):
        self.observers = []
        self.state = None

    def add_observer(self, observer):
        self.observers.append(observer)

    def set_state(self, state):
        self.state = state
        for obs in self.observers:
            obs.update(state)


subj = Subject()
obs1 = Observer()
obs2 = Observer()

subj.add_observer(obs1)
subj.add_observer(obs2)
subj.set_state(10)
