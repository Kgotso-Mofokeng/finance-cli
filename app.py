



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




def handle_command(command, args):
	if command == "init":
		print("init: not implemented yet")

	elif command == "set-income":
		print("set-income: not implemented yet")

	elif command == "set-savings":
		print("set-savings: not implemented yet")

	elif command == "add-category":
		print("add-category: not implemented yet")

	elif command == "set-budget":
		print("set-budget: not implemented yet")

	elif command == "add-expense":
		print("add-expense: not implemented yet")

	elif command == "summary":
		print("summary: not implemented yet")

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

	while running:
		try:
			user_input = input("> ").strip()
			if not user_input:
				continue

			parts = user_input.split()
			command = parts[0]
			args = parts[1:]

			running = handle_command(command, args)

		except KeyBoardInterrupt:
			print("\nExiting...")
			break

		except Exception as e:
			print(f"Error: {e}")

	print("Goodbye.")

if __name__ = "__main__":
	main()
