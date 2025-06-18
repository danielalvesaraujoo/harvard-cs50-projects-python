class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("Capacidade Errada")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return self.size * "🍪"

    def deposit(self, n):
        if n > self.capacity:
            raise ValueError("Capacidade Excedida")
        if self.size + n > self.capacity:
            raise ValueError("Capacidade Excedida")
        self._size += n

    def withdraw(self, n):
        if self.size < n:
            raise ValueError("Não é possível remover mais cookies do que a quantidade em deposito")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity


    @property
    def size(self):
       return self._size

