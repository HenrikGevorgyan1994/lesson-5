import sys


def summarize_components(components):
	"""Print component status lines and return a summary dictionary."""
	summary = {"done": 0, "in_progress": 0, "todo": 0}

	for component in components:
		name = component["name"]
		status = component["status"]

		if status == "done":
			print(f"  [x] {name} - ready")
			summary["done"] += 1
		elif status == "in_progress":
			print(f"  [~] {name} - in progress")
			summary["in_progress"] += 1
		else:
			print(f"  [ ] {name} - todo")
			summary["todo"] += 1

	return summary


def main():
	"""Run a simple project-status report for the first coding milestone."""
	project_name = "Genesis"
	components = [
		{"name": "Idea and README", "status": "done"},
		{"name": "First Python script", "status": "done"},
		{"name": "Dockerfile", "status": "in_progress"},
		{"name": "CI pipeline", "status": "todo"},
	]

	print(f"=== {project_name} status ===")
	summary = summarize_components(components)
	remaining = summary["in_progress"] + summary["todo"]

	print(
		f"Done: {summary['done']} | In progress: {summary['in_progress']} | "
		f"Todo: {summary['todo']}"
	)

	if remaining == 0:
		print("All components ready!")
	elif remaining == 1:
		print("Only 1 component left. Keep shipping.")
	else:
		print(f"{remaining} component(s) still to build. Onward.")

	return remaining


if __name__ == "__main__":
	sys.exit(main())
