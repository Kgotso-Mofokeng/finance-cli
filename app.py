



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
}


def handle_command(state, command, args):

	# Start a New Month
	if command == "init":
		if len(args) != 1:
			print("Usage: init <YYYY-MM>")
			return True

		state.update(create_empty_state())
		state["month"] = args[0]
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
		print(f"Budget for '{category}' set to R{amount:.2f}")

	elif command == "add-expense":
		print("add-expense: not implemented yet")

	elif command == "summary":
		print(f"\nMonth: {state['month']}")
		print(f"Income:  R{state['income']}")
		print(f"Savings: R{state['savings']}\n")

		print("Category Budgets:")
		for cat, amt in state["budgets"].items():
			print(f"  {cat:15} R{amt:.2f}")





	elif command == "help":
		print_help()

	elif command == "exit":
		return False

	else:
		print(f"Unkown command: '{command}'. Type 'help'.")

	return True



def main():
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
