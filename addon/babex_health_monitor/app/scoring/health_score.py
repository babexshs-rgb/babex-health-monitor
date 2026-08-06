class HealthScore:

    @staticmethod
    def calculate(results):

        if not results:
            return 0

        total = sum(result.score for result in results)

        return round(total / len(results))
