import json
import os
import sys

# super simple todo list, i just save it to a json file next to this script

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "tasks.json")


def load():
    # if theres no file yet i start with empty list
    if not os.path.exists(DB):
        return []
    with open(DB) as f:
        return json.load(f)


def save(tasks):
    # write the list back to the file
    with open(DB, "w") as f:
        json.dump(tasks, f, indent=2)


def show(tasks):
    if not tasks:
        print("nothing to do, go relax")
        return
    # x means done, space means not done
    for i, t in enumerate(tasks, 1):
        mark = "x" if t["done"] else " "
        print(f"{i:>2}. [{mark}] {t['text']}")


def main():
    tasks = load()
    args = sys.argv[1:]

    # no args just shows the list
    if not args or args[0] == "list":
        show(tasks)

    elif args[0] == "add":
        text = " ".join(args[1:])
        if not text:
            print("add what? give me some text")
            return
        tasks.append({"text": text, "done": False})
        save(tasks)
        print(f"added: {text}")

    elif args[0] == "done":
        # mark task number n as done
        n = int(args[1]) - 1
        tasks[n]["done"] = True
        save(tasks)
        print(f"marked done: {tasks[n]['text']}")

    elif args[0] == "rm":
        # delete task number n
        n = int(args[1]) - 1
        removed = tasks.pop(n)
        save(tasks)
        print(f"removed: {removed['text']}")

    else:
        print("commands: list | add <text> | done <n> | rm <n>")


if __name__ == "__main__":
    main()
