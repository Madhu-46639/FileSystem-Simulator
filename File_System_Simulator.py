class Node:
    def __init__(self, name, node_type):
        self.name = name
        self.type = node_type   # "file" or "dir"
        self.children = {}
        self.parent = None


class FileSystem:

    def __init__(self):
        self.root = Node("/", "dir")
        self.current = self.root


    def mkdir(self, name):
        if name not in self.current.children:
            new_dir = Node(name, "dir")
            new_dir.parent = self.current
            self.current.children[name] = new_dir
        else:
            print("Directory already exists")


    def touch(self, name):
        if name not in self.current.children:
            new_file = Node(name, "file")
            new_file.parent = self.current
            self.current.children[name] = new_file
        else:
            print("File already exists")


    def ls(self):
        for name in self.current.children:
            print(name)


    def cd(self, name):

        if name == "..":
            if self.current.parent:
                self.current = self.current.parent
            return

        if name in self.current.children:
            node = self.current.children[name]

            if node.type == "dir":
                self.current = node
            else:
                print("Not a directory")
        else:
            print("Directory not found")


    def pwd(self):
        node = self.current
        path = []

        while node:
            path.append(node.name)
            node = node.parent

        print("/".join(reversed(path)).replace("//", "/"))


fs = FileSystem()

while True:

    command = input(">> ").split()

    if not command:
        continue

    if command[0] == "mkdir":
        fs.mkdir(command[1])

    elif command[0] == "touch":
        fs.touch(command[1])

    elif command[0] == "ls":
        fs.ls()

    elif command[0] == "cd":
        fs.cd(command[1])

    elif command[0] == "pwd":
        fs.pwd()

    elif command[0] == "exit":
        break

    else:
        print("Unknown command")
