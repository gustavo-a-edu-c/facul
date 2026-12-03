class Task:
    def __init__(self, priority, description):
        self.priority = priority
        self.description = description

    def __lt__(self, other):
        return self.priority < other.priority

    def __str__(self):
        return f"[Prioridade {self.priority}] - {self.description}"


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        newNode = Node(data)
        if self.isEmpty():
            self.root = newNode
            return
        self.insertRecursive(self.root, newNode)

    def insertRecursive(self, currentNode, newNode):
        if newNode.data < currentNode.data:
            if currentNode.left is None:
                currentNode.left = newNode
            else:
                self.insertRecursive(currentNode.left, newNode)
        else:
            if currentNode.right is None:
                currentNode.right = newNode
            else:
                self.insertRecursive(currentNode.right, newNode)

    def isEmpty(self):
        return self.root is None

    def displayInOrder(self):
        """Exibe todas as tarefas em ordem crescente de prioridade (Esquerda -> Raiz -> Direita)."""
        if self.isEmpty():
            print("Nenhuma tarefa cadastrada.")
            return
        self._inOrderRecursive(self.root)

    def _inOrderRecursive(self, currentNode):
        if currentNode is not None:
            self._inOrderRecursive(currentNode.left)
            print(currentNode.data)
            self._inOrderRecursive(currentNode.right)

    def search(self, priority):
        """Busca uma tarefa pela prioridade descartando metade da árvore a cada passo."""
        return self._searchRecursive(self.root, priority)

    def _searchRecursive(self, currentNode, priority):
        if currentNode is None:
            return None
        if priority == currentNode.data.priority:
            return currentNode.data
        if priority < currentNode.data.priority:
            return self._searchRecursive(currentNode.left, priority)
        return self._searchRecursive(currentNode.right, priority)

    def remove(self, priority):
        """Remove uma tarefa pela prioridade e retorna a tarefa concluída."""
        self.root, removed_task = self._removeRecursive(self.root, priority)
        return removed_task

    def _removeRecursive(self, currentNode, priority):
        if currentNode is None:
            return None, None

        if priority < currentNode.data.priority:
            currentNode.left, removed_task = self._removeRecursive(currentNode.left, priority)
            return currentNode, removed_task
        elif priority > currentNode.data.priority:
            currentNode.right, removed_task = self._removeRecursive(currentNode.right, priority)
            return currentNode, removed_task

        removed_task = currentNode.data

        if currentNode.left is None:
            return currentNode.right, removed_task
        elif currentNode.right is None:
            return currentNode.left, removed_task

        successor = self._findMin(currentNode.right)
        currentNode.data = successor.data
        currentNode.right, _ = self._removeRecursive(currentNode.right, successor.data.priority)

        return currentNode, removed_task

    def _findMin(self, currentNode):
        while currentNode.left is not None:
            currentNode = currentNode.left
        return currentNode
