import os
import json

DATA_DIR = "data"

#helper
def ensure_data_dir():
	if not os.path.exists(DATA_DIR):
		os.makedirs(DATA_DIR)



def print_welcome():
	print("Personal Finance CLI")
	print("Type 'help' to see available commands.\n")



def print_help():
	print("""
Available commands:
	init
	set-income <amount>
	set-savings <amount>
	add-category <name> <type>
	set-budget <category> <amount>
	add-expense <category> <amount> <description>
	summary
	save
	load
	help
	exit
""")

def create_empty_state():
	return {
		"month": None,
		"income": None,
		"savings": None,
		"categories": {},	# name -> type
		"budgets": {},		# name -> amount
		"expenses": [],		# list of dicts
		"_dirty": False,
}

def calculate_actuals(expenses):
	totals = {}
	for e in expenses:
		cat = e["category"]
		totals[cat] = totals.get(cat, 0) + e["amount"]
	return totals

#helper
def save_state(state):
	if state["month"] is None:
		print("Nothing to save. No active month.")
		return False

	filename = os.path.join(DATA_DIR, f"{state['month']}.json")

	try:
		with open(filename, "w") as f:
			json.dump(state, f, indent=2)
		state["_dirty"] = False
		print(f"Saved data to {filename}")
		return True
	except Exception as e:
		print(f"Failed to save: {e}")
		return False

#helper
def validate_loaded_state(state):
	required_keys = {
		"month", "income", "savings",
		"categories", "budgets", "expenses"
	}

	if not required_keys.issubset(state.keys()):
		return False, "Missing required keys"

	# Type checks
	if state["income"] is not None and not isinstance(state["income"], (int, float)):
		return False, "Income must be a number or null"

	if state["savings"] is not None and not isinstance(state["savings"], (int, float)):
		return False, "Savings must be a number or null"

	# Logical check only if both exist
	if state["income"] is not None and state["savings"] is not None:
		if state["income"] < state["savings"]:
			return False, "Income less than savings"

	# Expense-category consistency
	for r in state["expenses"]:
		if e["category"] not in state["categories"]:
			return False, "Expense references unknown category"

		if not isinsance(e["amount"], (int, float)):
			return False, "Expense amount must be numeric"

	return True, None

def load_state(month):
	filename = os.path.join(DATA_DIR, f"{month}.json")

	if not os.path.exists(filename):
		print("No saved data for that month.")
		return None

	try:
		with open(filename, "r") as f:
			loaded = json.load(f)

		valid, error = validate_loaded_state(loaded)
		if not valid:
			print(f"Invalid save file: {error}")
			return None

		loaded["_dirty"] = False
		print(f"Loaded data for {month}")
		return loaded

	except json.JSONDecodeError:
		print("Save file is corrupted.")
		return None





def handle_command(state, command, args):

	# Start a New Month
	if command == "init":
		if len(args) != 1:
			print("Usage: init <YYYY-MM>")
			return True

		state.update(create_empty_state())
		state["month"] = args[0]
		state["_dirty"] = True
		print(f"Initialized budget for {state['month']}")

	elif command == "set-income":
		if len(args) != 1:
			print("Usage: set-income <amount>")
			return True
		amount = float(args[0])
		if amount <= 0:
			print("Income must be positive.")
			return True

		state["income"] = amount
		state["_dirty"] = True
		print(f"Monthly income set to R{amount:.2f}")

	elif command == "set-savings":
		if len(args) != 1:
			print("Usage: set-savings <amount>")
			return True
		amount = float(args[0])
		if state["income"] is None:
			print("Set income first.")
			return True

		state["savings"] = amount
		state["_dirty"] = True
		print(f"Monthly savings set to R{amount:.2f}")

	elif command == "add-category":
		if len(args) != 2:
			print("Usage: add-category <name> <fixed|variable|discretionary>")
			return True

		name, ctype = args
		if ctype not in ("fixed", "variable", "discretionary"):
			print("Invalid category type.")
			return True

		state["categories"][name] = ctype
		state["_dirty"] = True
		print(f"Category '{name}' added as {ctype}")

	elif command == "set-budget":
		if len(args) != 2:
			print("Usage: set-budget <category> <amount>")
			return True

		category, amount = args
		if category not in state["categories"]:
			print("Category does not exist.")
			return True

		amount = float(amount)
		if amount < 0:
			print("Budget must be positive.")
			return True
		state["budgets"][category] = amount
		state["_dirty"] = True
		print(f"Budget for '{category}' set to R{amount:.2f}")

	elif command == "add-expense":
		if len(args) < 3:
			print("Usage: add-expense <category> <amount> <description>")
			return True

		category = args[0]

		if category not in state["categories"]:
			print("Category does not exist.")
			return True

		try:
			amount = float(args[1])
		except ValueError:
			print("Amount must be a number.")
			return True
		amount = float(args[1])
		if amount <= 0:
			print("Expense amount must be positive.")
			return True

		description = " ".join(args[2:])

		expense = {
			"category": category,
			"amount": amount,
			"description": description

		}
		state["expenses"].append(expense)
		state["_dirty"] = True
		print(f"Recorded expense: R{amount:.2f} for {category}")

	elif command == "summary":

		# guard
		if state["month"] is None:
			print("No active month. Run: init <YYYY-MM>")
			return True

		if state["income"] is None:
			print("Income not set. Run: set-income <amount>")
			return True

		if state["savings"] is None:
			print("Savings not set. Run: set-savings <amount>")
			return True

		actuals = calculate_actuals(state["expenses"])

		print(f"\nMonth: {state['month']}")
		print(f"Income:  R{state['income']:.2f}")
		print(f"Savings: R{state['savings']:.2f}\n")

		print(f"{'category':15} {'Budget':>10} {'Actual':>10} {'Diff':>10}")
		print("_" * 50)

		total_spent = 0


		for category, budget in state["budgets"].items():
			actual = actuals.get(category, 0)
			diff = budget - actual
			total_spent += actual

			print(f"{category:15} R{budget:>8.2f} R{actual:>8.2f} R{diff:>8.2f}")

			if actual > budget:
				print(f"Overspent in {category}")

		remaining = state["income"] - state["savings"] - total_spent

		print("\n---------------------------------------------")
		print(f"Total spent:	R{total_spent:.2f}")
		print(f"Remaining cash:	R{remaining:.2f}")



	elif command == "help":
		print_help()

	elif command == "exit":
		if state["_dirty"]:
			choice = input("Unsaved changes. Save before exit? (y/n): ").lower()
			if choice == "y":
				save_state(state)
		return False

	elif command == "save":
		save_state(state)

	elif command == "load":
		if len(args) != 1:
			print("Usage: load <YYYY-MM>")
			return True

		if state["_dirty"]:
			print("Unsaved changes exist. Save first.")
			return True

		loaded = load_state(args[0])
		if loaded:
			state.clear()
			state.update(loaded)

	else:
		print(f"Unkown command: '{command}'. Type 'help'.")

	return True




def main():
	ensure_data_dir()

	print_welcome()
	running = True

	state = create_empty_state()

	while running:
		try:
			user_input = input("> ").strip()
			if not user_input:
				continue

			parts = user_input.split()
			command = parts[0]
			args = parts[1:]

			running = handle_command(state, command, args)

		except KeyboardInterrupt:
			print("\nExiting...")
			break

		except Exception as e:
			print(f"Error: {e}")

	print("Goodbye.")

if __name__ == "__main__":
	main()
