def report(summary):
    print(f"Planned: {summary['planned']:.2f} hrs")
    print(f"Actual: {summary['actual']:.2f} hrs")
    print(f"Average: {summary['average']:.2f} hrs/day")
    print(f"Best day: {summary['best_day']}")