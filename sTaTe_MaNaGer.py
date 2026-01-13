class misSionConTrol_sTaTeMaNaGer_StateManager:
    def __init__(self):
        self.state = {}

    def set_state(self, key, value):
        self.state[key] = value

    def get_state(self, key):
        return self.state.get(key)

    def get_all_state(self):
        return self.state.copy()

    def clear_state(self):
        self.state = {}

    def update_state(self, updates):
        self.state.update(updates)

    def state_exists(self, key):
        return key in self.state