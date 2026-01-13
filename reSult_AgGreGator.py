class misSionConTrol_reSultAgGreGator_ResultAggregator:
    def __init__(self):
        self.results = {}

    def add_result(self, query_id, result):
        self.results[query_id] = result

    def get_result(self, query_id):
        return self.results.get(query_id)

    def get_all_results(self):
        return self.results

    def aggregate(self):
        return {
            'q1': self.results.get('q1', {}),
            'q2': self.results.get('q2', {}),
            'q3': self.results.get('q3', {})
        }

    def validate_results(self):
        required_keys = {'q1', 'q2', 'q3'}
        return required_keys.issubset(self.results.keys())