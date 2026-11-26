"""
Composite pattern example.

Purpose: compose objects into a tree and let clients treat individual
objects (leaves) and groups (composites) uniformly through one interface.

  Folder (composite)
  ├── File (leaf)
  ├── File (leaf)
  └── Folder (composite)
      └── File (leaf)

Client calls size() / display() on the root — works for the whole tree.
"""

from composite import Folder
from leaf import File


def build_project_tree() -> tuple[Folder, Folder]:
    root = Folder("project")

    src = Folder("src")
    src.add(File("main.py", 1200))
    src.add(File("utils.py", 800))

    tests = Folder("tests")
    tests.add(File("test_main.py", 600))

    root.add(src)
    root.add(tests)
    root.add(File("README.md", 400))
    root.add(File(".gitignore", 50))
    return root, src


def main() -> None:
    tree, src = build_project_tree()

    print("=== Tree display (uniform API on root) ===")
    print(tree.display())
    print()

    print("=== Total size via root.size() ===")
    print(f"{tree.size()} B")
    print()

    # Client can also operate on a subtree the same way
    print("=== Subtree 'src' (same interface) ===")
    print(src.display())
    print(f"src size: {src.size()} B")
    print()

    print("=== Key idea ===")
    print("File and Folder share FileSystemItem.")
    print("Client code does not care which is a leaf vs a group.")


if __name__ == "__main__":
    main()
